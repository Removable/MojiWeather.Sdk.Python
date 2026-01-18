"""HTTP 客户端"""

from __future__ import annotations

import asyncio
import logging
from typing import TYPE_CHECKING, TypeVar

import httpx

from mojiweather.exceptions import ApiException, AuthenticationException

if TYPE_CHECKING:
    from mojiweather.config import MojiWeatherOptions
    from mojiweather.endpoints import EndpointInfo
    from mojiweather.location import LocationQuery
    from mojiweather.models.common import ApiResponse

logger = logging.getLogger(__name__)

T = TypeVar("T")


class MojiHttpClient:
    """墨迹天气 HTTP 客户端"""

    def __init__(self, options: MojiWeatherOptions) -> None:
        self._options = options
        self._client: httpx.Client | None = None
        self._async_client: httpx.AsyncClient | None = None

    def _get_client(self) -> httpx.Client:
        """获取同步 HTTP 客户端"""
        if self._client is None:
            self._client = httpx.Client(timeout=self._options.timeout)
        return self._client

    def _get_async_client(self) -> httpx.AsyncClient:
        """获取异步 HTTP 客户端"""
        if self._async_client is None:
            self._async_client = httpx.AsyncClient(timeout=self._options.timeout)
        return self._async_client

    def send(
        self,
        endpoint: EndpointInfo,
        location: LocationQuery,
        response_type: type[ApiResponse[T]],
        additional_parameters: dict[str, str] | None = None,
    ) -> ApiResponse[T]:
        """发送同步请求"""
        form_data = self._build_form_data(endpoint.token, location, additional_parameters)
        headers = {"Authorization": f"APPCODE {self._options.app_code}"}

        logger.debug("Sending request to %s for endpoint %s", endpoint.url, endpoint.name)

        retry_count = 0
        delay = self._options.retry.initial_delay

        while True:
            try:
                response = self._get_client().post(
                    endpoint.url,
                    data=form_data,
                    headers=headers,
                )
                return self._handle_response(response, endpoint, response_type)

            except httpx.HTTPStatusError as e:
                status_code = e.response.status_code
                if status_code in (401, 403):
                    self._handle_response(e.response, endpoint, response_type)

                if not self._should_retry(status_code, retry_count):
                    raise ApiException(
                        f"HTTP request to '{endpoint.name}' failed: {e}",
                        status_code=status_code,
                    ) from e

            except httpx.RequestError as e:
                if retry_count >= self._options.retry.max_retries:
                    raise ApiException(f"HTTP request to '{endpoint.name}' failed: {e}") from e

            retry_count += 1
            logger.warning(
                "Request to %s failed, retrying (%d/%d) after %.1fs",
                endpoint.name,
                retry_count,
                self._options.retry.max_retries,
                delay,
            )
            import time

            time.sleep(delay)
            delay *= self._options.retry.backoff_multiplier

    def _should_retry(self, status_code: int, retry_count: int) -> bool:
        """判断是否需要重试"""
        if retry_count >= self._options.retry.max_retries:
            return False

        if status_code == 429:
            return True

        return 500 <= status_code < 600

    async def send_async(
        self,
        endpoint: EndpointInfo,
        location: LocationQuery,
        response_type: type[ApiResponse[T]],
        additional_parameters: dict[str, str] | None = None,
    ) -> ApiResponse[T]:
        """发送异步请求"""
        form_data = self._build_form_data(endpoint.token, location, additional_parameters)
        headers = {"Authorization": f"APPCODE {self._options.app_code}"}

        logger.debug("Sending async request to %s for endpoint %s", endpoint.url, endpoint.name)

        retry_count = 0
        delay = self._options.retry.initial_delay

        while True:
            try:
                response = await self._get_async_client().post(
                    endpoint.url,
                    data=form_data,
                    headers=headers,
                )
                return self._handle_response(response, endpoint, response_type)

            except httpx.HTTPStatusError as e:
                status_code = e.response.status_code
                if status_code in (401, 403):
                    self._handle_response(e.response, endpoint, response_type)

                if not self._should_retry(status_code, retry_count):
                    raise ApiException(
                        f"HTTP request to '{endpoint.name}' failed: {e}",
                        status_code=status_code,
                    ) from e

            except httpx.RequestError as e:
                if retry_count >= self._options.retry.max_retries:
                    raise ApiException(f"HTTP request to '{endpoint.name}' failed: {e}") from e

            retry_count += 1
            logger.warning(
                "Async request to %s failed, retrying (%d/%d) after %.1fs",
                endpoint.name,
                retry_count,
                self._options.retry.max_retries,
                delay,
            )
            await asyncio.sleep(delay)
            delay *= self._options.retry.backoff_multiplier

    def _build_form_data(
        self,
        token: str,
        location: LocationQuery,
        additional_parameters: dict[str, str] | None,
    ) -> dict[str, str]:
        """构建表单数据"""
        form_data = {"token": token}
        form_data.update(location.to_form_parameters())

        if additional_parameters:
            for key, value in additional_parameters.items():
                if key not in form_data:
                    form_data[key] = value

        return form_data

    def _handle_response(
        self,
        response: httpx.Response,
        endpoint: EndpointInfo,
        response_type: type[ApiResponse[T]],
    ) -> ApiResponse[T]:
        """处理响应"""
        if response.status_code == 401:
            raise AuthenticationException(
                f"Invalid AppCode or insufficient permissions for endpoint '{endpoint.name}'."
            )

        if response.status_code == 403:
            raise AuthenticationException(
                f"Access forbidden (403) for endpoint '{endpoint.name}'. "
                f"This often means your SubscriptionTier (current: {self._options.tier.value}) "
                f"does not match the product you purchased in Alibaba Cloud API Market, "
                f"or your quota has been exhausted."
            )

        response.raise_for_status()
        content = response.text

        try:
            result = response_type.model_validate_json(content)

            if not result.is_success:
                logger.warning(
                    "API returned error for %s: Code=%d, Message=%s",
                    endpoint.name,
                    result.code,
                    result.message,
                )

            return result

        except Exception as e:
            preview = content[:200] + "..." if len(content) > 200 else content
            logger.error(
                "Failed to parse response from %s. Response preview: %s",
                endpoint.name,
                preview,
            )
            raise ApiException(
                f"Failed to parse '{endpoint.name}' response: {e}. Response preview: {preview}",
                status_code=response.status_code,
            ) from e

    def close(self) -> None:
        """关闭同步客户端"""
        if self._client is not None:
            self._client.close()
            self._client = None

    async def aclose(self) -> None:
        """关闭异步客户端"""
        if self._async_client is not None:
            await self._async_client.aclose()
            self._async_client = None

    def __enter__(self) -> MojiHttpClient:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    async def __aenter__(self) -> MojiHttpClient:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.aclose()

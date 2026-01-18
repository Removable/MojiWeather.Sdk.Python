"""HTTP 客户端测试"""

import httpx
import pytest

from mojiweather.config import MojiWeatherOptions, RetryOptions
from mojiweather.endpoints import EndpointInfo
from mojiweather.exceptions import ApiException, AuthenticationException
from mojiweather.http_client import MojiHttpClient
from mojiweather.location import LocationQuery
from mojiweather.models.common import ApiResponse
from mojiweather.models.weather import BriefConditionData


class TestMojiHttpClient:
    """HTTP 客户端测试"""

    def test_send_success_response(self) -> None:
        """成功响应返回解析数据"""
        api_response = ApiResponse.success(BriefConditionData())

        def handler(_request: httpx.Request) -> httpx.Response:
            return httpx.Response(200, json=api_response.model_dump(by_alias=True))

        client = httpx.Client(transport=httpx.MockTransport(handler))
        options = MojiWeatherOptions(app_code="test-app-code-12345", retry=RetryOptions(max_retries=0))
        http_client = MojiHttpClient(options)
        http_client._client = client

        endpoint = EndpointInfo(
            name="Test",
            token="token",
            base_url="https://test",
            path="/",
            minimum_tier=options.tier,
        )
        location = LocationQuery.from_coordinates(39.9, 116.4)

        response = http_client.send(endpoint, location, ApiResponse[BriefConditionData])

        assert response.is_success is True
        assert response.data is not None

    def test_send_unauthorized_raises(self) -> None:
        """401 时抛出认证异常"""

        def handler(_request: httpx.Request) -> httpx.Response:
            return httpx.Response(401, text="Unauthorized")

        client = httpx.Client(transport=httpx.MockTransport(handler))
        options = MojiWeatherOptions(app_code="test-app-code-12345", retry=RetryOptions(max_retries=0))
        http_client = MojiHttpClient(options)
        http_client._client = client

        endpoint = EndpointInfo(
            name="Test",
            token="token",
            base_url="https://test",
            path="/",
            minimum_tier=options.tier,
        )
        location = LocationQuery.from_coordinates(39.9, 116.4)

        with pytest.raises(AuthenticationException):
            http_client.send(endpoint, location, ApiResponse[BriefConditionData])

    def test_send_forbidden_raises_authentication_exception(self) -> None:
        """403 时抛出认证异常，并带有清晰的提示"""

        def handler(_request: httpx.Request) -> httpx.Response:
            return httpx.Response(403, text="Forbidden")

        client = httpx.Client(transport=httpx.MockTransport(handler))
        options = MojiWeatherOptions(app_code="test-app-code-12345", retry=RetryOptions(max_retries=0))
        http_client = MojiHttpClient(options)
        http_client._client = client

        endpoint = EndpointInfo(
            name="Test",
            token="token",
            base_url="https://test",
            path="/",
            minimum_tier=options.tier,
        )
        location = LocationQuery.from_coordinates(39.9, 116.4)

        with pytest.raises(AuthenticationException) as excinfo:
            http_client.send(endpoint, location, ApiResponse[BriefConditionData])

        assert "SubscriptionTier" in str(excinfo.value)
        assert "403" in str(excinfo.value)

    def test_send_http_error_raises(self) -> None:
        """非 2xx 状态抛出 API 异常"""

        def handler(_request: httpx.Request) -> httpx.Response:
            return httpx.Response(500, text="Server error")

        client = httpx.Client(transport=httpx.MockTransport(handler))
        options = MojiWeatherOptions(app_code="test-app-code-12345", retry=RetryOptions(max_retries=0))
        http_client = MojiHttpClient(options)
        http_client._client = client

        endpoint = EndpointInfo(
            name="Test",
            token="token",
            base_url="https://test",
            path="/",
            minimum_tier=options.tier,
        )
        location = LocationQuery.from_coordinates(39.9, 116.4)

        with pytest.raises(ApiException):
            http_client.send(endpoint, location, ApiResponse[BriefConditionData])

    def test_send_invalid_json_raises(self) -> None:
        """无效 JSON 抛出 API 异常"""

        def handler(_request: httpx.Request) -> httpx.Response:
            return httpx.Response(200, text="not json")

        client = httpx.Client(transport=httpx.MockTransport(handler))
        options = MojiWeatherOptions(app_code="test-app-code-12345", retry=RetryOptions(max_retries=0))
        http_client = MojiHttpClient(options)
        http_client._client = client

        endpoint = EndpointInfo(
            name="Test",
            token="token",
            base_url="https://test",
            path="/",
            minimum_tier=options.tier,
        )
        location = LocationQuery.from_coordinates(39.9, 116.4)

        with pytest.raises(ApiException):
            http_client.send(endpoint, location, ApiResponse[BriefConditionData])

    def test_send_client_error_no_retry(self) -> None:
        """4xx 不重试并直接抛出异常"""
        attempts = 0

        def handler(_request: httpx.Request) -> httpx.Response:
            nonlocal attempts
            attempts += 1
            return httpx.Response(404, text="Not Found")

        client = httpx.Client(transport=httpx.MockTransport(handler))
        options = MojiWeatherOptions(app_code="test-app-code-12345", retry=RetryOptions(max_retries=2))
        http_client = MojiHttpClient(options)
        http_client._client = client

        endpoint = EndpointInfo(
            name="Test",
            token="token",
            base_url="https://test",
            path="/",
            minimum_tier=options.tier,
        )
        location = LocationQuery.from_coordinates(39.9, 116.4)

        with pytest.raises(ApiException):
            http_client.send(endpoint, location, ApiResponse[BriefConditionData])

        assert attempts == 1

    @pytest.mark.asyncio
    async def test_send_async_client_error_no_retry(self) -> None:
        """异步 4xx 不重试并直接抛出异常"""
        attempts = 0

        def handler(_request: httpx.Request) -> httpx.Response:
            nonlocal attempts
            attempts += 1
            return httpx.Response(404, text="Not Found")

        client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
        options = MojiWeatherOptions(app_code="test-app-code-12345", retry=RetryOptions(max_retries=2))
        http_client = MojiHttpClient(options)
        http_client._async_client = client

        endpoint = EndpointInfo(
            name="Test",
            token="token",
            base_url="https://test",
            path="/",
            minimum_tier=options.tier,
        )
        location = LocationQuery.from_coordinates(39.9, 116.4)

        with pytest.raises(ApiException):
            await http_client.send_async(endpoint, location, ApiResponse[BriefConditionData])

        assert attempts == 1
        await client.aclose()

    @pytest.mark.asyncio
    async def test_send_async_forbidden_raises_authentication_exception(self) -> None:
        """异步 403 时抛出认证异常，并带有清晰的提示"""

        def handler(_request: httpx.Request) -> httpx.Response:
            return httpx.Response(403, text="Forbidden")

        client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
        options = MojiWeatherOptions(app_code="test-app-code-12345", retry=RetryOptions(max_retries=0))
        http_client = MojiHttpClient(options)
        http_client._async_client = client

        endpoint = EndpointInfo(
            name="Test",
            token="token",
            base_url="https://test",
            path="/",
            minimum_tier=options.tier,
        )
        location = LocationQuery.from_coordinates(39.9, 116.4)

        with pytest.raises(AuthenticationException) as excinfo:
            await http_client.send_async(endpoint, location, ApiResponse[BriefConditionData])

        assert "SubscriptionTier" in str(excinfo.value)
        assert "403" in str(excinfo.value)
        await client.aclose()

    @pytest.mark.asyncio
    async def test_send_async_success_response(self) -> None:
        """异步成功响应返回解析数据"""
        api_response = ApiResponse.success(BriefConditionData())

        def handler(_request: httpx.Request) -> httpx.Response:
            return httpx.Response(200, json=api_response.model_dump(by_alias=True))

        client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
        options = MojiWeatherOptions(app_code="test-app-code-12345", retry=RetryOptions(max_retries=0))
        http_client = MojiHttpClient(options)
        http_client._async_client = client

        endpoint = EndpointInfo(
            name="Test",
            token="token",
            base_url="https://test",
            path="/",
            minimum_tier=options.tier,
        )
        location = LocationQuery.from_coordinates(39.9, 116.4)

        response = await http_client.send_async(endpoint, location, ApiResponse[BriefConditionData])

        assert response.is_success is True
        assert response.data is not None
        await client.aclose()

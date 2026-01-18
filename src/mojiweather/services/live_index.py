"""生活指数服务"""

from __future__ import annotations

from typing import TYPE_CHECKING

from mojiweather.models.common import ApiResponse
from mojiweather.models.live_index import LiveIndexData

if TYPE_CHECKING:
    from mojiweather.endpoints import EndpointProvider
    from mojiweather.http_client import MojiHttpClient
    from mojiweather.location import LocationQuery


class LiveIndexService:
    """生活指数服务"""

    def __init__(self, http_client: MojiHttpClient, endpoint_provider: EndpointProvider) -> None:
        self._http_client = http_client
        self._endpoint_provider = endpoint_provider

    def get_live_index(self, location: LocationQuery) -> ApiResponse[LiveIndexData]:
        """获取生活指数"""
        endpoint = self._endpoint_provider.get_live_index(location)
        return self._http_client.send(endpoint, location, ApiResponse[LiveIndexData])

    async def get_live_index_async(self, location: LocationQuery) -> ApiResponse[LiveIndexData]:
        """获取生活指数 (异步)"""
        endpoint = self._endpoint_provider.get_live_index(location)
        return await self._http_client.send_async(endpoint, location, ApiResponse[LiveIndexData])

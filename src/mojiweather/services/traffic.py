"""限行数据服务"""

from __future__ import annotations

from typing import TYPE_CHECKING

from mojiweather.models.common import ApiResponse
from mojiweather.models.traffic import TrafficRestrictionData

if TYPE_CHECKING:
    from mojiweather.endpoints import EndpointProvider
    from mojiweather.http_client import MojiHttpClient
    from mojiweather.location import LocationQuery


class TrafficService:
    """限行数据服务"""

    def __init__(self, http_client: MojiHttpClient, endpoint_provider: EndpointProvider) -> None:
        self._http_client = http_client
        self._endpoint_provider = endpoint_provider

    def get_traffic_restriction(self, location: LocationQuery) -> ApiResponse[TrafficRestrictionData]:
        """获取限行数据"""
        endpoint = self._endpoint_provider.get_traffic_restriction(location)
        return self._http_client.send(endpoint, location, ApiResponse[TrafficRestrictionData])

    async def get_traffic_restriction_async(self, location: LocationQuery) -> ApiResponse[TrafficRestrictionData]:
        """获取限行数据 (异步)"""
        endpoint = self._endpoint_provider.get_traffic_restriction(location)
        return await self._http_client.send_async(endpoint, location, ApiResponse[TrafficRestrictionData])

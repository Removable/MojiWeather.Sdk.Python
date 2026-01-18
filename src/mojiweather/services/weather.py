"""天气实况服务"""

from __future__ import annotations

from typing import TYPE_CHECKING

from mojiweather.models.common import ApiResponse
from mojiweather.models.weather import BriefConditionData, DetailedConditionData

if TYPE_CHECKING:
    from mojiweather.endpoints import EndpointProvider
    from mojiweather.http_client import MojiHttpClient
    from mojiweather.location import LocationQuery


class WeatherService:
    """天气实况服务"""

    def __init__(self, http_client: MojiHttpClient, endpoint_provider: EndpointProvider) -> None:
        self._http_client = http_client
        self._endpoint_provider = endpoint_provider

    def get_brief_condition(self, location: LocationQuery) -> ApiResponse[BriefConditionData]:
        """获取精简天气实况"""
        endpoint = self._endpoint_provider.get_brief_condition(location)
        return self._http_client.send(endpoint, location, ApiResponse[BriefConditionData])

    async def get_brief_condition_async(self, location: LocationQuery) -> ApiResponse[BriefConditionData]:
        """获取精简天气实况 (异步)"""
        endpoint = self._endpoint_provider.get_brief_condition(location)
        return await self._http_client.send_async(endpoint, location, ApiResponse[BriefConditionData])

    def get_detailed_condition(self, location: LocationQuery) -> ApiResponse[DetailedConditionData]:
        """获取详细天气实况"""
        endpoint = self._endpoint_provider.get_detailed_condition(location)
        return self._http_client.send(endpoint, location, ApiResponse[DetailedConditionData])

    async def get_detailed_condition_async(self, location: LocationQuery) -> ApiResponse[DetailedConditionData]:
        """获取详细天气实况 (异步)"""
        endpoint = self._endpoint_provider.get_detailed_condition(location)
        return await self._http_client.send_async(endpoint, location, ApiResponse[DetailedConditionData])

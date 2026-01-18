"""空气质量服务"""

from __future__ import annotations

from typing import TYPE_CHECKING

from mojiweather.models.air_quality import AqiForecastData, BriefAqiData, DetailedAqiData
from mojiweather.models.common import ApiResponse

if TYPE_CHECKING:
    from mojiweather.endpoints import EndpointProvider
    from mojiweather.http_client import MojiHttpClient
    from mojiweather.location import LocationQuery


class AirQualityService:
    """空气质量服务"""

    def __init__(self, http_client: MojiHttpClient, endpoint_provider: EndpointProvider) -> None:
        self._http_client = http_client
        self._endpoint_provider = endpoint_provider

    def get_brief_aqi(self, location: LocationQuery) -> ApiResponse[BriefAqiData]:
        """获取精简 AQI"""
        endpoint = self._endpoint_provider.get_brief_aqi(location)
        return self._http_client.send(endpoint, location, ApiResponse[BriefAqiData])

    async def get_brief_aqi_async(self, location: LocationQuery) -> ApiResponse[BriefAqiData]:
        """获取精简 AQI (异步)"""
        endpoint = self._endpoint_provider.get_brief_aqi(location)
        return await self._http_client.send_async(endpoint, location, ApiResponse[BriefAqiData])

    def get_detailed_aqi(self, location: LocationQuery) -> ApiResponse[DetailedAqiData]:
        """获取详细 AQI"""
        endpoint = self._endpoint_provider.get_detailed_aqi(location)
        return self._http_client.send(endpoint, location, ApiResponse[DetailedAqiData])

    async def get_detailed_aqi_async(self, location: LocationQuery) -> ApiResponse[DetailedAqiData]:
        """获取详细 AQI (异步)"""
        endpoint = self._endpoint_provider.get_detailed_aqi(location)
        return await self._http_client.send_async(endpoint, location, ApiResponse[DetailedAqiData])

    def get_aqi_forecast_5days(self, location: LocationQuery) -> ApiResponse[AqiForecastData]:
        """获取5天 AQI 预报"""
        endpoint = self._endpoint_provider.get_aqi_forecast_5days(location)
        return self._http_client.send(endpoint, location, ApiResponse[AqiForecastData])

    async def get_aqi_forecast_5days_async(self, location: LocationQuery) -> ApiResponse[AqiForecastData]:
        """获取5天 AQI 预报 (异步)"""
        endpoint = self._endpoint_provider.get_aqi_forecast_5days(location)
        return await self._http_client.send_async(endpoint, location, ApiResponse[AqiForecastData])

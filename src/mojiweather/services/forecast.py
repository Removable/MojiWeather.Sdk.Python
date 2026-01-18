"""天气预报服务"""

from __future__ import annotations

from typing import TYPE_CHECKING

from mojiweather.models.common import ApiResponse
from mojiweather.models.forecast import (
    BriefDailyForecastData,
    DailyForecastData,
    HourlyForecastData,
    ShortForecastData,
)

if TYPE_CHECKING:
    from mojiweather.endpoints import EndpointProvider
    from mojiweather.http_client import MojiHttpClient
    from mojiweather.location import LocationQuery


class ForecastService:
    """天气预报服务"""

    def __init__(self, http_client: MojiHttpClient, endpoint_provider: EndpointProvider) -> None:
        self._http_client = http_client
        self._endpoint_provider = endpoint_provider

    def get_brief_forecast_3days(self, location: LocationQuery) -> ApiResponse[BriefDailyForecastData]:
        """获取3天精简天气预报"""
        endpoint = self._endpoint_provider.get_forecast_3days(location)
        return self._http_client.send(endpoint, location, ApiResponse[BriefDailyForecastData])

    async def get_brief_forecast_3days_async(self, location: LocationQuery) -> ApiResponse[BriefDailyForecastData]:
        """获取3天精简天气预报 (异步)"""
        endpoint = self._endpoint_provider.get_forecast_3days(location)
        return await self._http_client.send_async(endpoint, location, ApiResponse[BriefDailyForecastData])

    def get_brief_forecast_6days(self, location: LocationQuery) -> ApiResponse[BriefDailyForecastData]:
        """获取6天精简天气预报"""
        endpoint = self._endpoint_provider.get_forecast_6days(location)
        return self._http_client.send(endpoint, location, ApiResponse[BriefDailyForecastData])

    async def get_brief_forecast_6days_async(self, location: LocationQuery) -> ApiResponse[BriefDailyForecastData]:
        """获取6天精简天气预报 (异步)"""
        endpoint = self._endpoint_provider.get_forecast_6days(location)
        return await self._http_client.send_async(endpoint, location, ApiResponse[BriefDailyForecastData])

    def get_forecast_15days(self, location: LocationQuery) -> ApiResponse[DailyForecastData]:
        """获取15天天气预报"""
        endpoint = self._endpoint_provider.get_forecast_15days(location)
        return self._http_client.send(endpoint, location, ApiResponse[DailyForecastData])

    async def get_forecast_15days_async(self, location: LocationQuery) -> ApiResponse[DailyForecastData]:
        """获取15天天气预报 (异步)"""
        endpoint = self._endpoint_provider.get_forecast_15days(location)
        return await self._http_client.send_async(endpoint, location, ApiResponse[DailyForecastData])

    def get_forecast_24hours(self, location: LocationQuery) -> ApiResponse[HourlyForecastData]:
        """获取24小时天气预报"""
        endpoint = self._endpoint_provider.get_forecast_24hours(location)
        return self._http_client.send(endpoint, location, ApiResponse[HourlyForecastData])

    async def get_forecast_24hours_async(self, location: LocationQuery) -> ApiResponse[HourlyForecastData]:
        """获取24小时天气预报 (异步)"""
        endpoint = self._endpoint_provider.get_forecast_24hours(location)
        return await self._http_client.send_async(endpoint, location, ApiResponse[HourlyForecastData])

    def get_short_forecast(self, location: LocationQuery) -> ApiResponse[ShortForecastData]:
        """获取短时预报 (仅支持经纬度查询)"""
        endpoint = self._endpoint_provider.get_short_forecast(location)
        return self._http_client.send(endpoint, location, ApiResponse[ShortForecastData])

    async def get_short_forecast_async(self, location: LocationQuery) -> ApiResponse[ShortForecastData]:
        """获取短时预报 (仅支持经纬度查询, 异步)"""
        endpoint = self._endpoint_provider.get_short_forecast(location)
        return await self._http_client.send_async(endpoint, location, ApiResponse[ShortForecastData])

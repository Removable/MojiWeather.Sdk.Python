"""天气预警服务"""

from __future__ import annotations

from typing import TYPE_CHECKING

from mojiweather.models.alert import WeatherAlertData
from mojiweather.models.common import ApiResponse

if TYPE_CHECKING:
    from mojiweather.endpoints import EndpointProvider
    from mojiweather.http_client import MojiHttpClient
    from mojiweather.location import LocationQuery


class AlertService:
    """天气预警服务"""

    def __init__(self, http_client: MojiHttpClient, endpoint_provider: EndpointProvider) -> None:
        self._http_client = http_client
        self._endpoint_provider = endpoint_provider

    def get_alert(self, location: LocationQuery) -> ApiResponse[WeatherAlertData]:
        """获取天气预警"""
        endpoint = self._endpoint_provider.get_alert(location)
        return self._http_client.send(endpoint, location, ApiResponse[WeatherAlertData])

    async def get_alert_async(self, location: LocationQuery) -> ApiResponse[WeatherAlertData]:
        """获取天气预警 (异步)"""
        endpoint = self._endpoint_provider.get_alert(location)
        return await self._http_client.send_async(endpoint, location, ApiResponse[WeatherAlertData])

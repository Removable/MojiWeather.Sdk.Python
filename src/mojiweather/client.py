"""墨迹天气 SDK 客户端"""

from __future__ import annotations

from mojiweather.config import MojiWeatherOptions
from mojiweather.endpoints import EndpointProvider
from mojiweather.http_client import MojiHttpClient
from mojiweather.services.air_quality import AirQualityService
from mojiweather.services.alert import AlertService
from mojiweather.services.forecast import ForecastService
from mojiweather.services.live_index import LiveIndexService
from mojiweather.services.traffic import TrafficService
from mojiweather.services.weather import WeatherService


class MojiWeatherClient:
    """墨迹天气客户端"""

    def __init__(self, options: MojiWeatherOptions) -> None:
        """
        初始化墨迹天气客户端

        Args:
            options: SDK 配置选项
        """
        self._options = options
        self._http_client = MojiHttpClient(options)
        self._endpoint_provider = EndpointProvider(options)

        # 初始化服务
        self._weather = WeatherService(self._http_client, self._endpoint_provider)
        self._forecast = ForecastService(self._http_client, self._endpoint_provider)
        self._air_quality = AirQualityService(self._http_client, self._endpoint_provider)
        self._alert = AlertService(self._http_client, self._endpoint_provider)
        self._live_index = LiveIndexService(self._http_client, self._endpoint_provider)
        self._traffic = TrafficService(self._http_client, self._endpoint_provider)

    @property
    def weather(self) -> WeatherService:
        """天气实况服务"""
        return self._weather

    @property
    def forecast(self) -> ForecastService:
        """天气预报服务"""
        return self._forecast

    @property
    def air_quality(self) -> AirQualityService:
        """空气质量服务"""
        return self._air_quality

    @property
    def alert(self) -> AlertService:
        """天气预警服务"""
        return self._alert

    @property
    def live_index(self) -> LiveIndexService:
        """生活指数服务"""
        return self._live_index

    @property
    def traffic(self) -> TrafficService:
        """限行数据服务"""
        return self._traffic

    def close(self) -> None:
        """关闭客户端"""
        self._http_client.close()

    async def aclose(self) -> None:
        """关闭客户端 (异步)"""
        await self._http_client.aclose()

    def __enter__(self) -> MojiWeatherClient:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    async def __aenter__(self) -> MojiWeatherClient:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.aclose()

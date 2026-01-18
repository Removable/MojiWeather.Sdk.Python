"""端点配置和提供者"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from mojiweather.config import (
    CityIdTokens,
    CoordinatesTokens,
    MojiWeatherOptions,
    SubscriptionTier,
)
from mojiweather.exceptions import SubscriptionTierNotSupportedException
from mojiweather.location import LocationQuery


@dataclass(frozen=True)
class EndpointInfo:
    """端点信息"""

    name: str
    """端点名称"""

    token: str
    """端点 Token"""

    base_url: str
    """基础 URL"""

    path: str
    """路径"""

    minimum_tier: SubscriptionTier
    """最低订阅级别"""

    @property
    def url(self) -> str:
        """完整 URL"""
        return f"{self.base_url}{self.path}"


class EndpointProvider:
    """端点提供者 - 根据订阅级别和查询方式提供正确的端点配置"""

    # 经纬度查询方式的接口可用性
    _COORD_AVAILABILITY: dict[str, list[SubscriptionTier]] = {
        "briefaqi": [SubscriptionTier.TRIAL],
        "briefcondition": [SubscriptionTier.TRIAL, SubscriptionTier.PM25, SubscriptionTier.BASIC],
        "briefforecast3days": [SubscriptionTier.TRIAL],
        "alert": [SubscriptionTier.PM25, SubscriptionTier.BASIC, SubscriptionTier.PROFESSIONAL],
        "aqi": [SubscriptionTier.PM25, SubscriptionTier.BASIC, SubscriptionTier.PROFESSIONAL],
        "briefforecast6days": [SubscriptionTier.PM25, SubscriptionTier.BASIC],
        "limit": [SubscriptionTier.PM25, SubscriptionTier.BASIC, SubscriptionTier.PROFESSIONAL],
        "aqiforecast5days": [SubscriptionTier.PROFESSIONAL],
        "condition": [SubscriptionTier.PROFESSIONAL],
        "forecast15days": [SubscriptionTier.PROFESSIONAL],
        "forecast24hours": [SubscriptionTier.PROFESSIONAL],
        "index": [SubscriptionTier.PROFESSIONAL],
        "shortforecast": [SubscriptionTier.PROFESSIONAL],
    }

    # CityID查询方式的接口可用性
    _CITYID_AVAILABILITY: dict[str, list[SubscriptionTier]] = {
        "briefaqi": [SubscriptionTier.TRIAL],
        "briefcondition": [SubscriptionTier.TRIAL, SubscriptionTier.PM25],  # 注意：基础版CityID没有精简实况
        "briefforecast3days": [SubscriptionTier.TRIAL],
        "alert": [SubscriptionTier.PM25, SubscriptionTier.BASIC, SubscriptionTier.PROFESSIONAL],
        "aqi": [SubscriptionTier.PM25, SubscriptionTier.BASIC, SubscriptionTier.PROFESSIONAL],
        "briefforecast6days": [SubscriptionTier.PM25, SubscriptionTier.BASIC],
        "limit": [SubscriptionTier.PM25, SubscriptionTier.BASIC, SubscriptionTier.PROFESSIONAL],
        "aqiforecast5days": [SubscriptionTier.PROFESSIONAL],
        "condition": [SubscriptionTier.BASIC, SubscriptionTier.PROFESSIONAL],  # 注意：基础版CityID有天气实况
        "forecast15days": [SubscriptionTier.PROFESSIONAL],
        "forecast24hours": [SubscriptionTier.PROFESSIONAL],
        "index": [SubscriptionTier.PROFESSIONAL],
        # shortforecast 不支持 CityID 查询
    }

    _TIER_ORDER: dict[SubscriptionTier, int] = {
        SubscriptionTier.TRIAL: 0,
        SubscriptionTier.PM25: 1,
        SubscriptionTier.BASIC: 2,
        SubscriptionTier.PROFESSIONAL: 3,
    }

    def _get_minimum_tier(self, tiers: list[SubscriptionTier]) -> SubscriptionTier:
        return min(tiers, key=self._TIER_ORDER.__getitem__)

    def __init__(self, options: MojiWeatherOptions) -> None:
        self._options = options
        self._tokens = options.tokens

    def get_brief_aqi(self, location: LocationQuery) -> EndpointInfo:
        """获取精简 AQI 端点"""
        return self._create_endpoint(
            location,
            "精简AQI",
            "briefaqi",
            lambda t: t.brief_aqi,
            lambda t: t.brief_aqi,
        )

    def get_brief_condition(self, location: LocationQuery) -> EndpointInfo:
        """获取精简实况端点"""
        return self._create_endpoint(
            location,
            "精简实况",
            "briefcondition",
            lambda t: t.brief_condition,
            lambda t: t.brief_condition,
        )

    def get_forecast_3days(self, location: LocationQuery) -> EndpointInfo:
        """获取精简预报3天端点"""
        return self._create_endpoint(
            location,
            "精简预报3天",
            "briefforecast3days",
            lambda t: t.forecast_3days,
            lambda t: t.forecast_3days,
        )

    def get_forecast_6days(self, location: LocationQuery) -> EndpointInfo:
        """获取精简预报6天端点"""
        return self._create_endpoint(
            location,
            "精简预报6天",
            "briefforecast6days",
            lambda t: t.forecast_6days,
            lambda t: t.forecast_6days,
        )

    def get_forecast_15days(self, location: LocationQuery) -> EndpointInfo:
        """获取天气预报15天端点"""
        return self._create_endpoint(
            location,
            "天气预报15天",
            "forecast15days",
            lambda t: t.forecast_15days,
            lambda t: t.forecast_15days,
        )

    def get_forecast_24hours(self, location: LocationQuery) -> EndpointInfo:
        """获取天气预报24小时端点"""
        return self._create_endpoint(
            location,
            "天气预报24小时",
            "forecast24hours",
            lambda t: t.forecast_24hours,
            lambda t: t.forecast_24hours,
        )

    def get_short_forecast(self, location: LocationQuery) -> EndpointInfo:
        """获取短时预报端点 (仅支持经纬度查询)"""
        if not location.is_coordinates:
            raise SubscriptionTierNotSupportedException(
                "短时预报",
                "CityID",
                self._options.tier,
                [],
            )

        user_tier = self._options.tier
        path_suffix = "shortforecast"

        if path_suffix not in self._COORD_AVAILABILITY:
            raise ValueError(f"未知的接口路径: {path_suffix}")

        available_tiers = self._COORD_AVAILABILITY[path_suffix]
        if user_tier not in available_tiers:
            raise SubscriptionTierNotSupportedException("短时预报", "经纬度", user_tier, available_tiers)

        base_url = self._get_base_url(user_tier, is_coordinates=True)
        path = self._get_path(is_coordinates=True, path_suffix=path_suffix)
        minimum_tier = self._get_minimum_tier(available_tiers)

        return EndpointInfo(
            name="短时预报",
            token=self._tokens.coordinates.short_forecast,
            base_url=base_url,
            path=path,
            minimum_tier=minimum_tier,
        )

    def get_detailed_aqi(self, location: LocationQuery) -> EndpointInfo:
        """获取空气质量指数端点"""
        return self._create_endpoint(
            location,
            "空气质量指数",
            "aqi",
            lambda t: t.detailed_aqi,
            lambda t: t.detailed_aqi,
        )

    def get_aqi_forecast_5days(self, location: LocationQuery) -> EndpointInfo:
        """获取 AQI 预报5天端点"""
        return self._create_endpoint(
            location,
            "AQI预报5天",
            "aqiforecast5days",
            lambda t: t.aqi_forecast_5days,
            lambda t: t.aqi_forecast_5days,
        )

    def get_alert(self, location: LocationQuery) -> EndpointInfo:
        """获取天气预警端点"""
        return self._create_endpoint(
            location,
            "天气预警",
            "alert",
            lambda t: t.alert,
            lambda t: t.alert,
        )

    def get_live_index(self, location: LocationQuery) -> EndpointInfo:
        """获取生活指数端点"""
        return self._create_endpoint(
            location,
            "生活指数",
            "index",
            lambda t: t.live_index,
            lambda t: t.live_index,
        )

    def get_traffic_restriction(self, location: LocationQuery) -> EndpointInfo:
        """获取限行数据端点"""
        return self._create_endpoint(
            location,
            "限行数据",
            "limit",
            lambda t: t.traffic_restriction,
            lambda t: t.traffic_restriction,
        )

    def get_detailed_condition(self, location: LocationQuery) -> EndpointInfo:
        """获取天气实况端点"""
        return self._create_endpoint(
            location,
            "天气实况",
            "condition",
            lambda t: t.detailed_condition,
            lambda t: t.detailed_condition,
        )

    def _create_endpoint(
        self,
        location: LocationQuery,
        name: str,
        path_suffix: str,
        coord_token_selector: Callable[[CoordinatesTokens], str],
        cityid_token_selector: Callable[[CityIdTokens], str],
    ) -> EndpointInfo:
        """创建端点信息"""
        user_tier = self._options.tier
        is_coordinates = location.is_coordinates

        availability = self._COORD_AVAILABILITY if is_coordinates else self._CITYID_AVAILABILITY

        if path_suffix not in availability:
            query_type = "经纬度" if is_coordinates else "CityID"
            raise SubscriptionTierNotSupportedException(name, query_type, user_tier, [])

        available_tiers = availability[path_suffix]
        if user_tier not in available_tiers:
            query_type = "经纬度" if is_coordinates else "CityID"
            raise SubscriptionTierNotSupportedException(name, query_type, user_tier, available_tiers)

        token = (
            coord_token_selector(self._tokens.coordinates)
            if is_coordinates
            else cityid_token_selector(self._tokens.city_id)
        )
        base_url = self._get_base_url(user_tier, is_coordinates)
        path = self._get_path(is_coordinates, path_suffix)
        minimum_tier = self._get_minimum_tier(available_tiers)

        return EndpointInfo(
            name=name,
            token=token,
            base_url=base_url,
            path=path,
            minimum_tier=minimum_tier,
        )

    def _get_base_url(self, tier: SubscriptionTier, is_coordinates: bool) -> str:
        """根据订阅级别和查询类型获取 BaseUrl"""
        use_https = self._options.use_https

        urls = {
            # 试用版
            (SubscriptionTier.TRIAL, True, True): "https://freelat.mojicb.com",
            (SubscriptionTier.TRIAL, True, False): "http://apifreelat.market.alicloudapi.com",
            (SubscriptionTier.TRIAL, False, True): "https://freecityid.mojicb.com",
            (SubscriptionTier.TRIAL, False, False): "http://freecityid.market.alicloudapi.com",
            # PM2.5版
            (SubscriptionTier.PM25, True, True): "https://basiclat.mojicb.com",
            (SubscriptionTier.PM25, True, False): "http://mojibasic.market.alicloudapi.com",
            (SubscriptionTier.PM25, False, True): "https://basiccity.mojicb.com",
            (SubscriptionTier.PM25, False, False): "http://basiccity.market.alicloudapi.com",
            # 基础版
            (SubscriptionTier.BASIC, True, True): "https://aliv1.mojicb.com",
            (SubscriptionTier.BASIC, True, False): "http://aliv1.data.moji.com",
            (SubscriptionTier.BASIC, False, True): "https://aliv13.mojicb.com",
            (SubscriptionTier.BASIC, False, False): "http://aliv13.data.moji.com",
            # 专业版
            (SubscriptionTier.PROFESSIONAL, True, True): "https://aliv8.mojicb.com",
            (SubscriptionTier.PROFESSIONAL, True, False): "http://aliv8.data.moji.com",
            (SubscriptionTier.PROFESSIONAL, False, True): "https://aliv18.mojicb.com",
            (SubscriptionTier.PROFESSIONAL, False, False): "http://aliv18.data.moji.com",
        }

        key = (tier, is_coordinates, use_https)
        if key not in urls:
            raise ValueError(f"Unsupported tier: {tier}")

        return urls[key]

    def _get_path(self, is_coordinates: bool, path_suffix: str) -> str:
        """根据查询类型获取路径"""
        base_path = "/whapi/json/aliweather" if is_coordinates else "/whapi/json/alicityweather"
        return f"{base_path}/{path_suffix}"

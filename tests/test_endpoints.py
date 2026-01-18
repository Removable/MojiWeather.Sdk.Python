"""测试端点提供者模块"""

import pytest

from mojiweather.config import MojiWeatherOptions, SubscriptionTier
from mojiweather.endpoints import EndpointProvider
from mojiweather.exceptions import SubscriptionTierNotSupportedException
from mojiweather.location import LocationQuery


class TestEndpointProvider:
    """端点提供者测试"""

    def test_trial_tier_brief_condition_coordinates(self) -> None:
        """测试试用版经纬度精简实况"""
        options = MojiWeatherOptions(app_code="test-app-code-12345", tier=SubscriptionTier.TRIAL)
        provider = EndpointProvider(options)
        location = LocationQuery.from_coordinates(39.9042, 116.4074)

        endpoint = provider.get_brief_condition(location)

        assert endpoint.name == "精简实况"
        assert endpoint.base_url == "https://freelat.mojicb.com"
        assert endpoint.path == "/whapi/json/aliweather/briefcondition"

    def test_trial_tier_brief_condition_city_id(self) -> None:
        """测试试用版城市ID精简实况"""
        options = MojiWeatherOptions(app_code="test-app-code-12345", tier=SubscriptionTier.TRIAL)
        provider = EndpointProvider(options)
        location = LocationQuery.from_city_id(101010100)

        endpoint = provider.get_brief_condition(location)

        assert endpoint.name == "精简实况"
        assert endpoint.base_url == "https://freecityid.mojicb.com"
        assert endpoint.path == "/whapi/json/alicityweather/briefcondition"

    def test_professional_tier_detailed_condition(self) -> None:
        """测试专业版详细实况"""
        options = MojiWeatherOptions(app_code="test-app-code-12345", tier=SubscriptionTier.PROFESSIONAL)
        provider = EndpointProvider(options)
        location = LocationQuery.from_coordinates(39.9042, 116.4074)

        endpoint = provider.get_detailed_condition(location)

        assert endpoint.name == "天气实况"
        assert endpoint.base_url == "https://aliv8.mojicb.com"
        assert endpoint.path == "/whapi/json/aliweather/condition"

    def test_trial_tier_detailed_condition_raises(self) -> None:
        """测试试用版调用详细实况抛出异常"""
        options = MojiWeatherOptions(app_code="test-app-code-12345", tier=SubscriptionTier.TRIAL)
        provider = EndpointProvider(options)
        location = LocationQuery.from_coordinates(39.9042, 116.4074)

        with pytest.raises(SubscriptionTierNotSupportedException) as exc_info:
            provider.get_detailed_condition(location)

        assert exc_info.value.endpoint_name == "天气实况"
        assert exc_info.value.current_tier == SubscriptionTier.TRIAL

    def test_short_forecast_city_id_raises(self) -> None:
        """测试短时预报不支持城市ID查询"""
        options = MojiWeatherOptions(app_code="test-app-code-12345", tier=SubscriptionTier.PROFESSIONAL)
        provider = EndpointProvider(options)
        location = LocationQuery.from_city_id(101010100)

        with pytest.raises(SubscriptionTierNotSupportedException) as exc_info:
            provider.get_short_forecast(location)

        assert exc_info.value.query_type == "CityID"

    def test_http_url_when_use_https_false(self) -> None:
        """测试禁用 HTTPS 时的 URL"""
        options = MojiWeatherOptions(app_code="test-app-code-12345", tier=SubscriptionTier.TRIAL, use_https=False)
        provider = EndpointProvider(options)
        location = LocationQuery.from_coordinates(39.9042, 116.4074)

        endpoint = provider.get_brief_condition(location)

        assert endpoint.base_url == "http://apifreelat.market.alicloudapi.com"

    def test_basic_tier_brief_condition_coordinates(self) -> None:
        """测试基础版经纬度精简实况 (基础版支持)"""
        options = MojiWeatherOptions(app_code="test-app-code-12345", tier=SubscriptionTier.BASIC)
        provider = EndpointProvider(options)
        location = LocationQuery.from_coordinates(39.9042, 116.4074)

        endpoint = provider.get_brief_condition(location)

        assert endpoint.name == "精简实况"
        assert endpoint.base_url == "https://aliv1.mojicb.com"

    def test_basic_tier_brief_condition_city_id_raises(self) -> None:
        """测试基础版城市ID精简实况 (基础版CityID不支持精简实况)"""
        options = MojiWeatherOptions(app_code="test-app-code-12345", tier=SubscriptionTier.BASIC)
        provider = EndpointProvider(options)
        location = LocationQuery.from_city_id(101010100)

        with pytest.raises(SubscriptionTierNotSupportedException) as exc_info:
            provider.get_brief_condition(location)

        assert exc_info.value.query_type == "CityID"
        assert exc_info.value.current_tier == SubscriptionTier.BASIC

    def test_basic_tier_detailed_condition_city_id(self) -> None:
        """测试基础版城市ID详细实况 (基础版CityID支持详细实况)"""
        options = MojiWeatherOptions(app_code="test-app-code-12345", tier=SubscriptionTier.BASIC)
        provider = EndpointProvider(options)
        location = LocationQuery.from_city_id(101010100)

        endpoint = provider.get_detailed_condition(location)

        assert endpoint.name == "天气实况"
        assert endpoint.base_url == "https://aliv13.mojicb.com"

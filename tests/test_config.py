"""测试配置模块"""

import pytest

from mojiweather.config import (
    CityIdTokens,
    CoordinatesTokens,
    EndpointTokens,
    MojiWeatherOptions,
    RetryOptions,
    SubscriptionTier,
)


class TestSubscriptionTier:
    """订阅级别测试"""

    def test_tier_values(self) -> None:
        """测试订阅级别枚举值"""
        assert SubscriptionTier.TRIAL.value == "Trial"
        assert SubscriptionTier.PM25.value == "Pm25"
        assert SubscriptionTier.BASIC.value == "Basic"
        assert SubscriptionTier.PROFESSIONAL.value == "Professional"


class TestRetryOptions:
    """重试配置测试"""

    def test_default_values(self) -> None:
        """测试默认值"""
        options = RetryOptions()
        assert options.max_retries == 3
        assert options.initial_delay == 0.5
        assert options.backoff_multiplier == 2.0

    def test_custom_values(self) -> None:
        """测试自定义值"""
        options = RetryOptions(max_retries=5, initial_delay=1.0, backoff_multiplier=3.0)
        assert options.max_retries == 5
        assert options.initial_delay == 1.0
        assert options.backoff_multiplier == 3.0


class TestMojiWeatherOptions:
    """SDK 配置选项测试"""

    def test_required_app_code(self) -> None:
        """测试必需的 AppCode"""
        options = MojiWeatherOptions(app_code="test-app-code-12345")
        assert options.app_code == "test-app-code-12345"

    def test_app_code_stripped(self) -> None:
        """测试 AppCode 自动去空格"""
        options = MojiWeatherOptions(app_code="  test-app-code-12345  ")
        assert options.app_code == "test-app-code-12345"

    def test_default_values(self) -> None:
        """测试默认值"""
        options = MojiWeatherOptions(app_code="test-app-code-12345")
        assert options.tier == SubscriptionTier.TRIAL
        assert options.use_https is True
        assert options.timeout == 30.0

    def test_custom_tier(self) -> None:
        """测试自定义订阅级别"""
        options = MojiWeatherOptions(app_code="test-app-code-12345", tier=SubscriptionTier.PROFESSIONAL)
        assert options.tier == SubscriptionTier.PROFESSIONAL

    def test_invalid_app_code_raises(self) -> None:
        """测试非法 AppCode"""
        with pytest.raises(ValueError):
            MojiWeatherOptions(app_code="")

        with pytest.raises(ValueError):
            MojiWeatherOptions(app_code="short")

    def test_invalid_timeout_raises(self) -> None:
        """测试非法超时"""
        with pytest.raises(ValueError):
            MojiWeatherOptions(app_code="test-app-code-12345", timeout=0)

        with pytest.raises(ValueError):
            MojiWeatherOptions(app_code="test-app-code-12345", timeout=301)

    def test_invalid_retry_raises(self) -> None:
        """测试非法重试配置"""
        with pytest.raises(ValueError):
            MojiWeatherOptions(app_code="test-app-code-12345", retry=RetryOptions(max_retries=-1))

        with pytest.raises(ValueError):
            MojiWeatherOptions(app_code="test-app-code-12345", retry=RetryOptions(max_retries=11))

        with pytest.raises(ValueError):
            MojiWeatherOptions(app_code="test-app-code-12345", retry=RetryOptions(initial_delay=-0.1))

        with pytest.raises(ValueError):
            MojiWeatherOptions(app_code="test-app-code-12345", retry=RetryOptions(backoff_multiplier=0.5))


class TestEndpointTokens:
    """端点 Token 配置测试"""

    def test_default_coordinates_tokens(self) -> None:
        """测试默认经纬度 Token"""
        tokens = CoordinatesTokens()
        assert tokens.brief_aqi == "b87cea6abc73f77148534e03adff4d09"
        assert tokens.brief_condition == "a231972c3e7ba6b33d8ec71fd4774f5e"
        assert tokens.short_forecast == "bbc0fdc738a3877f3f72f69b1a4d30fe"

    def test_default_city_id_tokens(self) -> None:
        """测试默认城市ID Token"""
        tokens = CityIdTokens()
        assert tokens.brief_aqi == "4dc41ae4c14189b47b2dc00c85b9d124"
        assert tokens.brief_condition == "46e13b7aab9bb77ee3358c3b672a2ae4"

    def test_endpoint_tokens_structure(self) -> None:
        """测试 EndpointTokens 结构"""
        tokens = EndpointTokens()
        assert isinstance(tokens.coordinates, CoordinatesTokens)
        assert isinstance(tokens.city_id, CityIdTokens)

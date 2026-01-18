"""墨迹天气 SDK 配置"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class SubscriptionTier(str, Enum):
    """订阅级别"""

    TRIAL = "Trial"
    """试用版"""

    PM25 = "Pm25"
    """PM2.5版"""

    BASIC = "Basic"
    """基础版"""

    PROFESSIONAL = "Professional"
    """专业版"""


@dataclass
class RetryOptions:
    """重试配置"""

    max_retries: int = 3
    """最大重试次数"""

    initial_delay: float = 0.5
    """初始延迟时间 (秒)"""

    backoff_multiplier: float = 2.0
    """延迟时间乘数"""


@dataclass
class CoordinatesTokens:
    """经纬度查询方式的端点 Token"""

    brief_aqi: str = "b87cea6abc73f77148534e03adff4d09"
    brief_condition: str = "a231972c3e7ba6b33d8ec71fd4774f5e"
    forecast_3days: str = "443847fa1ffd4e69d929807d42c2db1b"
    alert: str = "d01246ac6284b5a591f875173e9e2a18"
    detailed_aqi: str = "6e9a127c311094245fc1b2aa6d0a54fd"
    forecast_6days: str = "0f9d7e535dfbfad15b8fd2a84fee3e36"
    traffic_restriction: str = "c712899b393c7b262dd7984f6eb52657"
    aqi_forecast_5days: str = "17dbf48dff33b6228f3199dce7b9a6d6"
    detailed_condition: str = "ff826c205f8f4a59701e64e9e64e01c4"
    forecast_15days: str = "7538f7246218bdbf795b329ab09cc524"
    forecast_24hours: str = "1b89050d9f64191d494c806f78e8ea36"
    live_index: str = "42b0c7e2e8d00d6e80d92797fe5360fd"
    short_forecast: str = "bbc0fdc738a3877f3f72f69b1a4d30fe"


@dataclass
class CityIdTokens:
    """城市ID查询方式的端点 Token"""

    brief_aqi: str = "4dc41ae4c14189b47b2dc00c85b9d124"
    brief_condition: str = "46e13b7aab9bb77ee3358c3b672a2ae4"
    forecast_3days: str = "677282c2f1b3d718152c4e25ed434bc4"
    alert: str = "7ebe966ee2e04bbd8cdbc0b84f7f3bc7"
    detailed_aqi: str = "8b36edf8e3444047812be3a59d27bab9"
    forecast_6days: str = "073854b56a84f8a4956ba3e273f6c9d7"
    traffic_restriction: str = "27200005b3475f8b0e26428f9bfb13e9"
    aqi_forecast_5days: str = "0418c1f4e5e66405d33556418189d2d0"
    detailed_condition: str = "50b53ff8dd7d9fa320d3d3ca32cf8ed1"
    forecast_15days: str = "f9f212e1996e79e0e602b08ea297ffb0"
    forecast_24hours: str = "008d2ad9197090c5dddc76f583616606"
    live_index: str = "5944a84ec4a071359cc4f6928b797f91"


@dataclass
class EndpointTokens:
    """API 端点 Token 配置"""

    coordinates: CoordinatesTokens = field(default_factory=CoordinatesTokens)
    """经纬度查询的 Token 配置"""

    city_id: CityIdTokens = field(default_factory=CityIdTokens)
    """城市ID查询的 Token 配置"""


@dataclass
class MojiWeatherOptions:
    """墨迹天气 SDK 配置选项"""

    app_code: str
    """阿里云 API 市场的 AppCode"""

    def __post_init__(self) -> None:
        """配置校验"""
        errors: list[str] = []

        normalized_app_code = self.app_code.strip() if self.app_code else ""

        if not normalized_app_code:
            errors.append("AppCode 是必填项，请提供阿里云 API 市场的 AppCode。")
        elif len(normalized_app_code) < 10:
            errors.append("AppCode 可能无效，请检查阿里云 API 市场的 AppCode。")

        if self.timeout <= 0:
            errors.append("超时时间必须大于 0。")
        elif self.timeout > 300:
            errors.append("超时时间不应超过 5 分钟。")

        if self.retry.max_retries < 0:
            errors.append("最大重试次数不能为负数。")
        elif self.retry.max_retries > 10:
            errors.append("最大重试次数不应超过 10。")

        if self.retry.initial_delay < 0:
            errors.append("初始延迟不能为负数。")

        if self.retry.backoff_multiplier < 1.0:
            errors.append("重试延迟乘数必须大于等于 1.0。")

        if errors:
            raise ValueError(" ".join(errors))

        self.app_code = normalized_app_code

    tier: SubscriptionTier = SubscriptionTier.TRIAL
    """订阅级别"""

    use_https: bool = True
    """是否使用 HTTPS"""

    timeout: float = 30.0
    """请求超时时间 (秒)"""

    retry: RetryOptions = field(default_factory=RetryOptions)
    """重试配置"""

    tokens: EndpointTokens = field(default_factory=EndpointTokens)
    """端点 Token 配置 (可选覆盖默认值)"""

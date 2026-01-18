"""墨迹天气 SDK 异常类"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from mojiweather.config import SubscriptionTier


class MojiWeatherException(Exception):
    """墨迹天气 SDK 基础异常"""

    pass


class ApiException(MojiWeatherException):
    """API 请求或响应解析异常"""

    def __init__(self, message: str, status_code: int | None = None) -> None:
        super().__init__(message)
        self.status_code = status_code


class AuthenticationException(MojiWeatherException):
    """认证失败异常 (AppCode 无效或权限不足)"""

    pass


class SubscriptionTierNotSupportedException(MojiWeatherException):
    """当前订阅级别不支持请求的接口"""

    def __init__(
        self,
        endpoint_name: str,
        query_type: str,
        current_tier: SubscriptionTier,
        required_tiers: list[SubscriptionTier],
    ) -> None:
        self.endpoint_name = endpoint_name
        self.query_type = query_type
        self.current_tier = current_tier
        self.required_tiers = required_tiers

        tiers_str = ", ".join(t.value for t in required_tiers)
        super().__init__(
            f"接口 '{endpoint_name}'（{query_type}查询）需要订阅级别: {tiers_str}，"
            f"当前配置的订阅级别为: {current_tier.value}"
        )

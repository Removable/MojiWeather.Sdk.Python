"""
墨迹天气 SDK

用于访问阿里云 API 市场的墨迹天气服务
"""

from mojiweather.client import MojiWeatherClient
from mojiweather.config import (
    EndpointTokens,
    MojiWeatherOptions,
    RetryOptions,
    SubscriptionTier,
)
from mojiweather.exceptions import (
    ApiException,
    AuthenticationException,
    MojiWeatherException,
    SubscriptionTierNotSupportedException,
)
from mojiweather.location import CityIdQuery, CoordinatesQuery, LocationQuery

__version__ = "0.1.0"

__all__ = [
    # Client
    "MojiWeatherClient",
    # Config
    "MojiWeatherOptions",
    "SubscriptionTier",
    "RetryOptions",
    "EndpointTokens",
    # Location
    "LocationQuery",
    "CoordinatesQuery",
    "CityIdQuery",
    # Exceptions
    "MojiWeatherException",
    "ApiException",
    "AuthenticationException",
    "SubscriptionTierNotSupportedException",
]

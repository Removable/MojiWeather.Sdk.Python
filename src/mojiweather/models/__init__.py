"""数据模型"""

from mojiweather.models.air_quality import (
    AqiForecast,
    AqiForecastData,
    BriefAqi,
    BriefAqiData,
    DetailedAqi,
    DetailedAqiData,
)
from mojiweather.models.alert import WeatherAlert, WeatherAlertData
from mojiweather.models.common import ApiResponse, CityInfo, ResponseContext
from mojiweather.models.forecast import (
    BriefDailyForecast,
    BriefDailyForecastData,
    ConfirmInfo,
    DailyForecast,
    DailyForecastData,
    HourlyForecast,
    HourlyForecastData,
    PercentInfo,
    ShortForecast,
    ShortForecastData,
)
from mojiweather.models.live_index import LiveIndex, LiveIndexData
from mojiweather.models.traffic import TrafficRestriction, TrafficRestrictionData
from mojiweather.models.weather import (
    BriefCondition,
    BriefConditionData,
    DetailedCondition,
    DetailedConditionData,
)

__all__ = [
    # Common
    "ApiResponse",
    "CityInfo",
    "ResponseContext",
    # Weather
    "BriefCondition",
    "BriefConditionData",
    "DetailedCondition",
    "DetailedConditionData",
    # Forecast
    "BriefDailyForecast",
    "BriefDailyForecastData",
    "DailyForecast",
    "DailyForecastData",
    "HourlyForecast",
    "HourlyForecastData",
    "ShortForecast",
    "ShortForecastData",
    "PercentInfo",
    "ConfirmInfo",
    # Air Quality
    "BriefAqi",
    "BriefAqiData",
    "DetailedAqi",
    "DetailedAqiData",
    "AqiForecast",
    "AqiForecastData",
    # Alert
    "WeatherAlert",
    "WeatherAlertData",
    # Live Index
    "LiveIndex",
    "LiveIndexData",
    # Traffic
    "TrafficRestriction",
    "TrafficRestrictionData",
]

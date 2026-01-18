"""天气预报模型"""

from __future__ import annotations

import datetime as dt
from datetime import UTC

from pydantic import BaseModel, Field, computed_field

from mojiweather.models.common import CityInfo


class BriefDailyForecast(BaseModel):
    """精简日天气预报"""

    condition_day: str | None = Field(default=None, alias="conditionDay")
    """白天天气现象"""

    condition_id_day: str | None = Field(default=None, alias="conditionIdDay")
    """白天天气id"""

    condition_id_night: str | None = Field(default=None, alias="conditionIdNight")
    """夜间天气id"""

    condition_night: str | None = Field(default=None, alias="conditionNight")
    """夜间天气现象"""

    humidity: str | None = None
    """相对湿度 (%)"""

    predict_date: str | None = Field(default=None, alias="predictDate")
    """预报日期"""

    temp_day: int = Field(alias="tempDay")
    """白天温度 (摄氏度)"""

    temp_night: int = Field(alias="tempNight")
    """夜间温度 (摄氏度)"""

    update_time: str | None = Field(default=None, alias="updatetime")
    """更新时间 (秒)"""

    wind_degrees_day: str | None = Field(default=None, alias="windDegreesDay")
    """白天风向角度 (度)"""

    wind_degrees_night: str | None = Field(default=None, alias="windDegreesNight")
    """夜间风向角度 (度)"""

    wind_dir_day: str | None = Field(default=None, alias="windDirDay")
    """白天风向"""

    wind_dir_night: str | None = Field(default=None, alias="windDirNight")
    """夜间风向"""

    wind_level_day: str | None = Field(default=None, alias="windLevelDay")
    """白天风级"""

    wind_level_night: str | None = Field(default=None, alias="windLevelNight")
    """夜间风级"""

    wind_speed_day: str | None = Field(default=None, alias="windSpeedDay")
    """白天风速 (米/秒)"""

    wind_speed_night: str | None = Field(default=None, alias="windSpeedNight")
    """夜间风速 (米/秒)"""

    pop: str | None = None
    """降水概率"""

    @computed_field
    @property
    def humidity_value(self) -> int | None:
        """相对湿度数值"""
        return int(self.humidity) if self.humidity and self.humidity.isdigit() else None

    @computed_field
    @property
    def pop_value(self) -> int | None:
        """降水概率数值"""
        return int(self.pop) if self.pop and self.pop.isdigit() else None

    @computed_field
    @property
    def update_time_value(self) -> int | None:
        """更新时间数值 (Unix 时间戳秒)"""
        return int(self.update_time) if self.update_time and self.update_time.isdigit() else None

    @computed_field
    @property
    def condition_id_day_value(self) -> int | None:
        """白天天气 id 数值"""
        return int(self.condition_id_day) if self.condition_id_day and self.condition_id_day.isdigit() else None

    @computed_field
    @property
    def condition_id_night_value(self) -> int | None:
        """夜间天气 id 数值"""
        return int(self.condition_id_night) if self.condition_id_night and self.condition_id_night.isdigit() else None

    @computed_field
    @property
    def wind_degrees_day_value(self) -> int | None:
        """白天风向角度数值 (度)"""
        return int(self.wind_degrees_day) if self.wind_degrees_day and self.wind_degrees_day.isdigit() else None

    @computed_field
    @property
    def wind_degrees_night_value(self) -> int | None:
        """夜间风向角度数值 (度)"""
        return int(self.wind_degrees_night) if self.wind_degrees_night and self.wind_degrees_night.isdigit() else None

    @computed_field
    @property
    def wind_level_day_value(self) -> int | None:
        """白天风级数值"""
        return int(self.wind_level_day) if self.wind_level_day and self.wind_level_day.isdigit() else None

    @computed_field
    @property
    def wind_level_night_value(self) -> int | None:
        """夜间风级数值"""
        return int(self.wind_level_night) if self.wind_level_night and self.wind_level_night.isdigit() else None

    @computed_field
    @property
    def wind_speed_day_value(self) -> float | None:
        """白天风速数值 (米/秒)"""
        if self.wind_speed_day:
            try:
                return float(self.wind_speed_day)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def wind_speed_night_value(self) -> float | None:
        """夜间风速数值 (米/秒)"""
        if self.wind_speed_night:
            try:
                return float(self.wind_speed_night)
            except ValueError:
                return None
        return None


class BriefDailyForecastData(BaseModel):
    """精简日预报数据"""

    city: CityInfo | None = None
    """城市信息"""

    forecasts: list[BriefDailyForecast] | None = Field(default=None, alias="forecast")
    """预报列表"""


class DailyForecast(BaseModel):
    """日天气预报"""

    condition_day: str | None = Field(default=None, alias="conditionDay")
    """白天天气现象"""

    condition_id_day: str | None = Field(default=None, alias="conditionIdDay")
    """白天天气图标"""

    condition_id_night: str | None = Field(default=None, alias="conditionIdNight")
    """夜间天气图标"""

    condition_night: str | None = Field(default=None, alias="conditionNight")
    """夜间天气现象"""

    humidity: str | None = None
    """相对湿度 (%)"""

    moonphase: str | None = None
    """月相"""

    moonrise: str | None = None
    """月出时间"""

    moonset: str | None = None
    """月落时间"""

    pop: str | None = None
    """降水概率"""

    predict_date: str | None = Field(default=None, alias="predictDate")
    """预测日期 (yyyy-MM-dd)"""

    qpf: str | None = None
    """未来一天降水预报 (毫米)"""

    sunrise: str | None = None
    """日出时间"""

    sunset: str | None = None
    """日落时间"""

    temp_day: str | None = Field(default=None, alias="tempDay")
    """白天温度 (摄氏度)"""

    temp_night: str | None = Field(default=None, alias="tempNight")
    """夜间温度 (摄氏度)"""

    update_time: str | None = Field(default=None, alias="updatetime")
    """更新时间 (秒)"""

    uv_index: str | None = Field(default=None, alias="uvi")
    """紫外线指数"""

    wind_degrees_day: str | None = Field(default=None, alias="windDegreesDay")
    """白天风向角度 (度)"""

    wind_degrees_night: str | None = Field(default=None, alias="windDegreesNight")
    """夜间风向角度 (度)"""

    wind_dir_day: str | None = Field(default=None, alias="windDirDay")
    """白天风向"""

    wind_dir_night: str | None = Field(default=None, alias="windDirNight")
    """夜间风向"""

    wind_level_day: str | None = Field(default=None, alias="windLevelDay")
    """白天风级"""

    wind_level_night: str | None = Field(default=None, alias="windLevelNight")
    """夜间风级"""

    wind_speed_day: str | None = Field(default=None, alias="windSpeedDay")
    """白天风速 (米/秒)"""

    wind_speed_night: str | None = Field(default=None, alias="windSpeedNight")
    """夜间风速 (米/秒)"""

    @computed_field
    @property
    def humidity_value(self) -> int | None:
        """相对湿度数值"""
        return int(self.humidity) if self.humidity and self.humidity.isdigit() else None

    @computed_field
    @property
    def moonrise_time(self) -> dt.datetime | None:
        """月出时间"""
        if not self.moonrise:
            return None
        try:
            return dt.datetime.strptime(self.moonrise, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            return None

    @computed_field
    @property
    def moonset_time(self) -> dt.datetime | None:
        """月落时间"""
        if not self.moonset:
            return None
        try:
            return dt.datetime.strptime(self.moonset, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            return None

    @computed_field
    @property
    def predict_date_value(self) -> dt.date | None:
        """预测日期"""
        if not self.predict_date:
            return None
        try:
            return dt.datetime.strptime(self.predict_date, "%Y-%m-%d").date()
        except ValueError:
            return None

    @computed_field
    @property
    def sunrise_time(self) -> dt.datetime | None:
        """日出时间"""
        if not self.sunrise:
            return None
        try:
            return dt.datetime.strptime(self.sunrise, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            return None

    @computed_field
    @property
    def sunset_time(self) -> dt.datetime | None:
        """日落时间"""
        if not self.sunset:
            return None
        try:
            return dt.datetime.strptime(self.sunset, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            return None

    @computed_field
    @property
    def pop_value(self) -> int | None:
        """降水概率数值"""
        return int(self.pop) if self.pop and self.pop.isdigit() else None

    @computed_field
    @property
    def qpf_value(self) -> float | None:
        """降水预报数值"""
        if self.qpf:
            try:
                return float(self.qpf)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def temp_day_value(self) -> int | None:
        """白天温度数值"""
        if self.temp_day:
            try:
                return int(self.temp_day)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def temp_night_value(self) -> int | None:
        """夜间温度数值"""
        if self.temp_night:
            try:
                return int(self.temp_night)
            except ValueError:
                return None
        return None


class DailyForecastData(BaseModel):
    """日预报数据"""

    city: CityInfo | None = None
    """城市信息"""

    forecasts: list[DailyForecast] | None = Field(default=None, alias="forecast")
    """预报列表"""


class HourlyForecast(BaseModel):
    """小时天气预报"""

    condition: str | None = None
    """天气状况"""

    condition_id: str | None = Field(default=None, alias="conditionId")
    """天气现象id"""

    date: str | None = None
    """预报日期 (yyyy-MM-dd)"""

    hour: str | None = None
    """小时"""

    humidity: str | None = None
    """湿度 (%)"""

    ice: str | None = None
    """降冰量 (毫米)"""

    icon_day: str | None = Field(default=None, alias="iconDay")
    """白天icon"""

    icon_night: str | None = Field(default=None, alias="iconNight")
    """夜间icon"""

    pop: str | None = None
    """降水概率"""

    pressure: str | None = None
    """气压 (百帕)"""

    qpf: str | None = None
    """未来一小时降水预报 (毫米)"""

    real_feel: str | None = Field(default=None, alias="realFeel")
    """体感温度 (摄氏度)"""

    snow: str | None = None
    """降雪量 (mm)"""

    temp: str | None = None
    """实时温度 (摄氏度)"""

    update_time: str | None = Field(default=None, alias="updatetime")
    """更新时间 (yyyy-MM-dd HH:mm:ss)"""

    uvi: str | None = None
    """紫外线强度"""

    wind_degrees: str | None = Field(default=None, alias="windDegrees")
    """风向角度 (度)"""

    wind_dir: str | None = Field(default=None, alias="windDir")
    """风向"""

    wind_speed: str | None = Field(default=None, alias="windSpeed")
    """风速 (千米/时)"""

    wind_level: str | None = Field(default=None, alias="windlevel")
    """风力等级"""

    @computed_field
    @property
    def hour_value(self) -> int | None:
        """小时数值"""
        return int(self.hour) if self.hour and self.hour.isdigit() else None

    @computed_field
    @property
    def date_value(self) -> dt.date | None:
        """预测日期"""
        if not self.date:
            return None
        try:
            return dt.datetime.strptime(self.date, "%Y-%m-%d").date()
        except ValueError:
            return None

    @computed_field
    @property
    def condition_id_value(self) -> int | None:
        """天气现象 id 数值"""
        return int(self.condition_id) if self.condition_id and self.condition_id.isdigit() else None

    @computed_field
    @property
    def humidity_value(self) -> int | None:
        """湿度数值"""
        return int(self.humidity) if self.humidity and self.humidity.isdigit() else None

    @computed_field
    @property
    def ice_value(self) -> float | None:
        """降冰量数值 (毫米)"""
        if self.ice:
            try:
                return float(self.ice)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def pop_value(self) -> int | None:
        """降水概率数值"""
        return int(self.pop) if self.pop and self.pop.isdigit() else None

    @computed_field
    @property
    def pressure_value(self) -> int | None:
        """气压数值 (百帕)"""
        return int(self.pressure) if self.pressure and self.pressure.isdigit() else None

    @computed_field
    @property
    def qpf_value(self) -> float | None:
        """降水预报数值 (毫米)"""
        if self.qpf:
            try:
                return float(self.qpf)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def real_feel_value(self) -> int | None:
        """体感温度数值"""
        return int(self.real_feel) if self.real_feel and self.real_feel.isdigit() else None

    @computed_field
    @property
    def snow_value(self) -> float | None:
        """降雪量数值 (mm)"""
        if self.snow:
            try:
                return float(self.snow)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def temp_value(self) -> int | None:
        """实时温度数值"""
        if self.temp:
            try:
                return int(self.temp)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def uvi_value(self) -> int | None:
        """紫外线强度数值"""
        return int(self.uvi) if self.uvi and self.uvi.isdigit() else None

    @computed_field
    @property
    def wind_degrees_value(self) -> int | None:
        """风向角度数值 (度)"""
        return int(self.wind_degrees) if self.wind_degrees and self.wind_degrees.isdigit() else None

    @computed_field
    @property
    def wind_speed_value(self) -> float | None:
        """风速数值 (千米/时)"""
        if self.wind_speed:
            try:
                return float(self.wind_speed)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def wind_level_value(self) -> int | None:
        """风力等级数值"""
        return int(self.wind_level) if self.wind_level and self.wind_level.isdigit() else None


class HourlyForecastData(BaseModel):
    """小时预报数据"""

    city: CityInfo | None = None
    """城市信息"""

    forecasts: list[HourlyForecast] | None = Field(default=None, alias="hourly")
    """小时预报列表"""


class PercentInfo(BaseModel):
    """短时雨强数据"""

    dbz: int = 0
    """雷达反射强度"""

    description: str | None = Field(default=None, alias="desc")
    """降雨级别描述"""

    icon: int = -1
    """天气图标 (-1表示无图标)"""

    percent: float = 0.0
    """短时雨强 [0,0.063)无雨 [0.063,0.33)小雨 [0.33,0.66)中雨 [0.66,1]大雨"""


class ConfirmInfo(BaseModel):
    """确认信息"""

    comfirm_icon: int = Field(default=255, alias="comfirmIcon")
    """确认图标 (255表示未知)"""

    comfirm_icon_desc: str | None = Field(default=None, alias="comfirmIconDesc")
    """确认图标描述"""

    is_confirm: int = Field(default=0, alias="isConfirm")
    """是否确认 (0代表未确认，1代表已确认)"""


class ShortForecast(BaseModel):
    """短时天气预报"""

    banner: str | None = None
    """简短预报文案"""

    confirm_info: ConfirmInfo | None = Field(default=None, alias="confirmInfo")
    """确认信息"""

    is_correct: int = Field(default=255, alias="isCorrect")
    """是否正确 (255表示未知)"""

    is_feedback: int = Field(default=0, alias="isFeedback")
    """是否反馈 (0代表未反馈，1代表已反馈)"""

    near_rain: str | None = Field(default=None, alias="nearRain")
    """附近降雨信息"""

    notice: str | None = None
    """完整预报文案"""

    percent: list[PercentInfo] = Field(default_factory=list)
    """短时雨强"""

    rain: int = 0
    """是否降水 (0代表当前位置没有降水，1代表有降水)"""

    rain_last_time: int = Field(default=0, alias="rainLastTime")
    """降水持续时间 (分钟)"""

    sf_condition: int = Field(default=0, alias="sfCondition")
    """反演实况"""

    timestamp: int = 0
    """更新时间戳 (UTC时间戳/毫秒)"""

    @computed_field
    @property
    def update_time(self) -> dt.datetime | None:
        """更新时间 (UTC)"""
        if not self.timestamp:
            return None
        return dt.datetime.fromtimestamp(self.timestamp / 1000, tz=UTC)


class ShortForecastData(BaseModel):
    """短时预报数据"""

    city: CityInfo | None = None
    """城市信息"""

    short_forecast: ShortForecast | None = Field(default=None, alias="sfc")
    """短时预报"""

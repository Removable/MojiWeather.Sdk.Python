"""天气实况模型"""

from __future__ import annotations

from pydantic import BaseModel, Field, computed_field

from mojiweather.models.common import CityInfo


class BriefCondition(BaseModel):
    """精简天气实况"""

    condition: str | None = None
    """实时天气现象"""

    humidity: str | None = None
    """湿度 (%)"""

    icon: str | None = None
    """天气icon"""

    temperature: str | None = Field(default=None, alias="temp")
    """温度 (摄氏度)"""

    update_time: str | None = Field(default=None, alias="updatetime")
    """发布时间 (秒)"""

    visibility: str | None = Field(default=None, alias="vis")
    """能见度 (m)"""

    wind_degrees: str | None = Field(default=None, alias="windDegrees")
    """风向角度 (度)"""

    wind_direction: str | None = Field(default=None, alias="windDir")
    """风向"""

    wind_level: str | None = Field(default=None, alias="windLevel")
    """风级"""

    @computed_field
    @property
    def humidity_value(self) -> int | None:
        """湿度数值"""
        return int(self.humidity) if self.humidity and self.humidity.isdigit() else None

    @computed_field
    @property
    def temperature_value(self) -> int | None:
        """温度数值"""
        if self.temperature:
            try:
                return int(self.temperature)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def update_time_value(self) -> int | None:
        """发布时间数值 (Unix 时间戳秒)"""
        return int(self.update_time) if self.update_time and self.update_time.isdigit() else None

    @computed_field
    @property
    def visibility_value(self) -> int | None:
        """能见度数值 (m)"""
        return int(self.visibility) if self.visibility and self.visibility.isdigit() else None

    @computed_field
    @property
    def wind_degrees_value(self) -> int | None:
        """风向角度数值 (度)"""
        return int(self.wind_degrees) if self.wind_degrees and self.wind_degrees.isdigit() else None

    @computed_field
    @property
    def wind_level_value(self) -> int | None:
        """风级数值"""
        return int(self.wind_level) if self.wind_level and self.wind_level.isdigit() else None


class BriefConditionData(BaseModel):
    """精简天气实况数据"""

    city: CityInfo | None = None
    """城市信息"""

    condition: BriefCondition | None = None
    """天气实况"""


class DetailedCondition(BaseModel):
    """详细天气实况"""

    condition: str | None = None
    """实时天气现象"""

    condition_id: str | None = Field(default=None, alias="conditionId")
    """实时天气id"""

    humidity: str | None = None
    """湿度 (%)"""

    icon: str | None = None
    """天气图标ID"""

    pressure: str | None = None
    """气压 (百帕)"""

    real_feel: str | None = Field(default=None, alias="realFeel")
    """体感温度 (摄氏度)"""

    sun_rise: str | None = Field(default=None, alias="sunRise")
    """日出时间 (yyyy-MM-dd HH:mm:ss)"""

    sun_set: str | None = Field(default=None, alias="sunSet")
    """日落时间 (yyyy-MM-dd HH:mm:ss)"""

    temperature: str | None = Field(default=None, alias="temp")
    """温度 (摄氏度)"""

    tips: str | None = None
    """一句话提示"""

    update_time: str | None = Field(default=None, alias="updatetime")
    """发布时间 (yyyy-MM-dd HH:mm:ss)"""

    uv_index: str | None = Field(default=None, alias="uvi")
    """紫外线强度"""

    visibility: str | None = Field(default=None, alias="vis")
    """能见度 (m)"""

    wind_degrees: str | None = Field(default=None, alias="windDegrees")
    """风向角度 (度)"""

    wind_direction: str | None = Field(default=None, alias="windDir")
    """风向"""

    wind_level: str | None = Field(default=None, alias="windLevel")
    """风级"""

    wind_speed: str | None = Field(default=None, alias="windSpeed")
    """风速 (m/s)"""

    @computed_field
    @property
    def condition_id_value(self) -> int | None:
        """实时天气 id 数值"""
        return int(self.condition_id) if self.condition_id and self.condition_id.isdigit() else None

    @computed_field
    @property
    def humidity_value(self) -> int | None:
        """湿度数值"""
        return int(self.humidity) if self.humidity and self.humidity.isdigit() else None

    @computed_field
    @property
    def pressure_value(self) -> int | None:
        """气压数值"""
        return int(self.pressure) if self.pressure and self.pressure.isdigit() else None

    @computed_field
    @property
    def real_feel_value(self) -> int | None:
        """体感温度数值"""
        if self.real_feel:
            try:
                return int(self.real_feel)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def temperature_value(self) -> int | None:
        """温度数值"""
        if self.temperature:
            try:
                return int(self.temperature)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def uv_index_value(self) -> int | None:
        """紫外线强度数值"""
        return int(self.uv_index) if self.uv_index and self.uv_index.isdigit() else None

    @computed_field
    @property
    def visibility_value(self) -> int | None:
        """能见度数值"""
        return int(self.visibility) if self.visibility and self.visibility.isdigit() else None

    @computed_field
    @property
    def wind_degrees_value(self) -> int | None:
        """风向角度数值 (度)"""
        return int(self.wind_degrees) if self.wind_degrees and self.wind_degrees.isdigit() else None

    @computed_field
    @property
    def wind_level_value(self) -> int | None:
        """风级数值"""
        return int(self.wind_level) if self.wind_level and self.wind_level.isdigit() else None

    @computed_field
    @property
    def wind_speed_value(self) -> float | None:
        """风速数值 (m/s)"""
        if self.wind_speed:
            try:
                return float(self.wind_speed)
            except ValueError:
                return None
        return None


class DetailedConditionData(BaseModel):
    """详细天气实况数据"""

    city: CityInfo | None = None
    """城市信息"""

    condition: DetailedCondition | None = None
    """天气实况"""

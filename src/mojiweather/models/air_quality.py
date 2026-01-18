"""空气质量模型"""

from __future__ import annotations

import datetime as dt
from datetime import UTC

from pydantic import BaseModel, Field, computed_field

from mojiweather.models.common import CityInfo


class BriefAqi(BaseModel):
    """精简空气质量指数"""

    value: str
    """AQI值"""

    city_name: str = Field(alias="cityName")
    """城市名称"""

    publish_timestamp: str = Field(alias="pubtime")
    """更新时间（时间戳，单位毫秒）"""

    @computed_field
    @property
    def value_number(self) -> int | None:
        """AQI数值"""
        return int(self.value) if self.value and self.value.isdigit() else None

    @computed_field
    @property
    def publish_timestamp_value(self) -> int | None:
        """更新时间戳数值 (毫秒)"""
        return int(self.publish_timestamp) if self.publish_timestamp and self.publish_timestamp.isdigit() else None

    @computed_field
    @property
    def publish_time(self) -> dt.datetime | None:
        """更新时间 (UTC)"""
        ts = self.publish_timestamp_value
        return dt.datetime.fromtimestamp(ts / 1000, tz=UTC) if ts else None


class BriefAqiData(BaseModel):
    """精简AQI数据"""

    city: CityInfo | None = None
    """城市信息"""

    aqi: BriefAqi | None = None
    """AQI信息"""


class DetailedAqi(BaseModel):
    """详细空气质量指数"""

    city_name: str = Field(alias="cityName")
    """城市名称"""

    publish_timestamp: str = Field(alias="pubtime")
    """发布时间戳（UTC时间戳，单位毫秒）"""

    value: str
    """空气质量指数值"""

    co: str
    """一氧化碳指数"""

    no2: str
    """二氧化氮指数"""

    o3: str
    """臭氧指数"""

    pm25: str
    """PM2.5指数"""

    pm10: str
    """PM10指数"""

    rank: str
    """全国排名"""

    co_concentration: str = Field(alias="coC")
    """一氧化碳浓度 (mg/m3)"""

    no2_concentration: str = Field(alias="no2C")
    """二氧化氮浓度 (ug/m3)"""

    o3_concentration: str = Field(alias="o3C")
    """臭氧浓度 (ug/m3)"""

    pm10_concentration: str = Field(alias="pm10C")
    """PM10浓度 (ug/m3)"""

    so2_concentration: str = Field(alias="so2C")
    """二氧化硫浓度 (ug/m3)"""

    pm25_concentration: str = Field(alias="pm25C")
    """PM2.5浓度 (ug/m3)"""

    so2: str
    """二氧化硫指数"""

    @computed_field
    @property
    def value_number(self) -> int | None:
        """空气质量指数数值"""
        return int(self.value) if self.value and self.value.isdigit() else None

    @computed_field
    @property
    def co_value(self) -> int | None:
        """一氧化碳指数数值"""
        return int(self.co) if self.co and self.co.isdigit() else None

    @computed_field
    @property
    def no2_value(self) -> int | None:
        """二氧化氮指数数值"""
        return int(self.no2) if self.no2 and self.no2.isdigit() else None

    @computed_field
    @property
    def o3_value(self) -> int | None:
        """臭氧指数数值"""
        return int(self.o3) if self.o3 and self.o3.isdigit() else None

    @computed_field
    @property
    def pm10_value(self) -> int | None:
        """PM10 指数数值"""
        return int(self.pm10) if self.pm10 and self.pm10.isdigit() else None

    @computed_field
    @property
    def rank_value(self) -> int | None:
        """全国排名数值"""
        return int(self.rank) if self.rank and self.rank.isdigit() else None

    @computed_field
    @property
    def co_concentration_value(self) -> float | None:
        """一氧化碳浓度数值 (mg/m3)"""
        if self.co_concentration:
            try:
                return float(self.co_concentration)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def no2_concentration_value(self) -> float | None:
        """二氧化氮浓度数值 (ug/m3)"""
        if self.no2_concentration:
            try:
                return float(self.no2_concentration)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def o3_concentration_value(self) -> float | None:
        """臭氧浓度数值 (ug/m3)"""
        if self.o3_concentration:
            try:
                return float(self.o3_concentration)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def pm10_concentration_value(self) -> float | None:
        """PM10 浓度数值 (ug/m3)"""
        if self.pm10_concentration:
            try:
                return float(self.pm10_concentration)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def so2_concentration_value(self) -> float | None:
        """二氧化硫浓度数值 (ug/m3)"""
        if self.so2_concentration:
            try:
                return float(self.so2_concentration)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def pm25_concentration_value(self) -> float | None:
        """PM2.5 浓度数值 (ug/m3)"""
        if self.pm25_concentration:
            try:
                return float(self.pm25_concentration)
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def so2_value(self) -> int | None:
        """二氧化硫指数数值"""
        return int(self.so2) if self.so2 and self.so2.isdigit() else None

    @computed_field
    @property
    def pm25_value(self) -> int | None:
        """PM2.5指数数值"""
        return int(self.pm25) if self.pm25 and self.pm25.isdigit() else None

    @computed_field
    @property
    def publish_time(self) -> dt.datetime | None:
        """发布时间 (UTC)"""
        if self.publish_timestamp and self.publish_timestamp.isdigit():
            return dt.datetime.fromtimestamp(int(self.publish_timestamp) / 1000, tz=UTC)
        return None


class DetailedAqiData(BaseModel):
    """详细AQI数据"""

    city: CityInfo | None = None
    """城市信息"""

    aqi: DetailedAqi | None = None
    """AQI信息"""


class AqiForecast(BaseModel):
    """AQI预报"""

    publish_time: str = Field(alias="publishTime")
    """发布日期 (yyyy-MM-dd HH:mm:ss)"""

    value: int
    """AQI值"""

    date: str
    """预测日期 (yyyy-MM-dd)"""

    @computed_field
    @property
    def publish_time_value(self) -> dt.datetime | None:
        """发布时间"""
        try:
            return dt.datetime.strptime(self.publish_time, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            return None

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


class AqiForecastData(BaseModel):
    """AQI预报数据"""

    city: CityInfo | None = None
    """城市信息"""

    forecasts: list[AqiForecast] | None = Field(default=None, alias="aqiForecast")
    """AQI预报列表"""

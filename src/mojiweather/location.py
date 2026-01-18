"""位置查询"""

from __future__ import annotations

import math
from abc import ABC, abstractmethod
from dataclasses import dataclass


def _validate_coordinates(lat: float, lon: float) -> None:
    """校验经纬度范围与有效性"""
    if not math.isfinite(lat) or not math.isfinite(lon):
        raise ValueError("经纬度必须为有效数字。")

    if lat < -90 or lat > 90:
        raise ValueError("纬度必须在 -90 到 90 之间。")

    if lon < -180 or lon > 180:
        raise ValueError("经度必须在 -180 到 180 之间。")


class LocationQuery(ABC):
    """位置查询抽象基类，支持经纬度或城市ID两种查询方式"""

    @staticmethod
    def from_coordinates(lat: float, lon: float) -> CoordinatesQuery:
        """通过经纬度创建位置查询"""
        _validate_coordinates(lat, lon)
        return CoordinatesQuery(lat=lat, lon=lon)

    @staticmethod
    def from_city_id(city_id: int) -> CityIdQuery:
        """通过城市ID创建位置查询"""
        return CityIdQuery(city_id=city_id)

    @property
    @abstractmethod
    def is_coordinates(self) -> bool:
        """是否为经纬度查询"""
        ...

    @abstractmethod
    def to_form_parameters(self) -> dict[str, str]:
        """获取用于 API 请求的表单参数"""
        ...


@dataclass(frozen=True)
class CoordinatesQuery(LocationQuery):
    """经纬度位置查询"""

    lat: float
    """纬度"""

    lon: float
    """经度"""

    def __post_init__(self) -> None:
        _validate_coordinates(self.lat, self.lon)

    @property
    def is_coordinates(self) -> bool:
        return True

    def to_form_parameters(self) -> dict[str, str]:
        return {
            "lat": format(self.lat, ".15g"),
            "lon": format(self.lon, ".15g"),
        }


@dataclass(frozen=True)
class CityIdQuery(LocationQuery):
    """城市ID位置查询"""

    city_id: int
    """城市ID"""

    @property
    def is_coordinates(self) -> bool:
        return False

    def to_form_parameters(self) -> dict[str, str]:
        return {"cityId": str(self.city_id)}

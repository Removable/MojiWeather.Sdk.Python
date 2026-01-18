"""测试位置查询模块"""

import pytest

from mojiweather.location import CityIdQuery, CoordinatesQuery, LocationQuery


class TestLocationQuery:
    """位置查询测试"""

    def test_from_coordinates(self) -> None:
        """测试经纬度查询"""
        location = LocationQuery.from_coordinates(39.9042, 116.4074)
        assert isinstance(location, CoordinatesQuery)
        assert location.lat == 39.9042
        assert location.lon == 116.4074

    def test_from_coordinates_invalid(self) -> None:
        """测试非法经纬度"""
        with pytest.raises(ValueError):
            LocationQuery.from_coordinates(91.0, 116.4)

        with pytest.raises(ValueError):
            LocationQuery.from_coordinates(39.9, 181.0)

        with pytest.raises(ValueError):
            LocationQuery.from_coordinates(float("nan"), 116.4)

        with pytest.raises(ValueError):
            LocationQuery.from_coordinates(39.9, float("inf"))

    def test_from_city_id(self) -> None:
        """测试城市ID查询"""
        location = LocationQuery.from_city_id(101010100)
        assert isinstance(location, CityIdQuery)
        assert location.city_id == 101010100


class TestCoordinatesQuery:
    """经纬度查询测试"""

    def test_is_coordinates(self) -> None:
        """测试是否为经纬度查询"""
        query = CoordinatesQuery(lat=39.9042, lon=116.4074)
        assert query.is_coordinates is True

    def test_to_form_parameters(self) -> None:
        """测试表单参数"""
        query = CoordinatesQuery(lat=39.9042, lon=116.4074)
        params = query.to_form_parameters()
        assert params == {"lat": "39.9042", "lon": "116.4074"}

    def test_frozen(self) -> None:
        """测试不可变"""
        query = CoordinatesQuery(lat=39.9042, lon=116.4074)
        with pytest.raises(AttributeError):
            query.lat = 40.0  # type: ignore[misc]


class TestCityIdQuery:
    """城市ID查询测试"""

    def test_is_coordinates(self) -> None:
        """测试是否为经纬度查询"""
        query = CityIdQuery(city_id=101010100)
        assert query.is_coordinates is False

    def test_to_form_parameters(self) -> None:
        """测试表单参数"""
        query = CityIdQuery(city_id=101010100)
        params = query.to_form_parameters()
        assert params == {"cityId": "101010100"}

    def test_frozen(self) -> None:
        """测试不可变"""
        query = CityIdQuery(city_id=101010100)
        with pytest.raises(AttributeError):
            query.city_id = 200  # type: ignore[misc]

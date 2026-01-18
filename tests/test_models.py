"""测试数据模型"""

from mojiweather.models import (
    ApiResponse,
    BriefAqi,
    BriefCondition,
    BriefConditionData,
    CityInfo,
    ShortForecast,
    TrafficRestriction,
    WeatherAlert,
)


class TestCityInfo:
    """城市信息测试"""

    def test_from_json(self) -> None:
        """测试 JSON 解析"""
        json_data = {
            "cityId": 101010100,
            "counname": "中国",
            "ianatimezone": "Asia/Shanghai",
            "name": "北京",
            "pname": "北京",
            "timezone": "+8",
            "secondaryname": "北京市",
        }
        city = CityInfo.model_validate(json_data)

        assert city.city_id == 101010100
        assert city.country_name == "中国"
        assert city.name == "北京"
        assert city.province_name == "北京"


class TestBriefCondition:
    """精简天气实况测试"""

    def test_from_json(self) -> None:
        """测试 JSON 解析"""
        json_data = {
            "condition": "晴",
            "humidity": "45",
            "icon": "0",
            "temp": "25",
            "updatetime": "1234567890",
            "vis": "10000",
            "windDegrees": "180",
            "windDir": "南风",
            "windLevel": "3",
        }
        condition = BriefCondition.model_validate(json_data)

        assert condition.condition == "晴"
        assert condition.humidity == "45"
        assert condition.humidity_value == 45
        assert condition.temperature == "25"
        assert condition.temperature_value == 25
        assert condition.wind_direction == "南风"

    def test_computed_fields_with_invalid_values(self) -> None:
        """测试无效值的计算字段"""
        condition = BriefCondition(humidity="abc", temp="-10")

        assert condition.humidity_value is None
        assert condition.temperature_value == -10


class TestApiResponse:
    """API 响应测试"""

    def test_success_response(self) -> None:
        """测试成功响应"""
        json_data = {
            "code": 0,
            "msg": "success",
            "data": {
                "city": {"cityId": 101010100, "name": "北京"},
                "condition": {"condition": "晴", "temp": "25"},
            },
        }
        response = ApiResponse[BriefConditionData].model_validate(json_data)

        assert response.is_success is True
        assert response.code == 0
        assert response.data is not None
        assert response.data.condition is not None
        assert response.data.condition.condition == "晴"

    def test_failure_response(self) -> None:
        """测试失败响应"""
        json_data = {"code": -1, "msg": "error", "data": None}
        response = ApiResponse[BriefConditionData].model_validate(json_data)

        assert response.is_success is False
        assert response.code == -1
        assert response.message == "error"


class TestBriefAqi:
    """精简 AQI 测试"""

    def test_from_json(self) -> None:
        """测试 JSON 解析"""
        json_data = {
            "value": "85",
            "cityName": "北京",
            "pubtime": "1705123456000",
        }
        aqi = BriefAqi.model_validate(json_data)

        assert aqi.value == "85"
        assert aqi.value_number == 85
        assert aqi.city_name == "北京"
        assert aqi.publish_timestamp == "1705123456000"
        assert aqi.publish_time is not None


class TestShortForecast:
    """短时预报模型测试"""

    def test_update_time_empty_timestamp(self) -> None:
        """测试空时间戳返回 None"""
        forecast = ShortForecast(timestamp=0)
        assert forecast.update_time is None


class TestWeatherAlert:
    """天气预警测试"""

    def test_defense_description(self) -> None:
        """测试防御指南描述"""
        alert = WeatherAlert(
            content="test",
            land_defense_id="1,2,3",
            port_defense_id="27,28",
        )

        assert alert.land_defense_description == ["室内活动", "多做运动", "准备药品"]
        assert alert.port_defense_description == ["轮渡停航", "船舶回港"]

    def test_empty_defense_id(self) -> None:
        """测试空防御指南ID"""
        alert = WeatherAlert(content="test")

        assert alert.land_defense_description is None
        assert alert.port_defense_description is None


class TestTrafficRestriction:
    """限行数据测试"""

    def test_prompt_description_no_limit(self) -> None:
        """测试不限行"""
        restriction = TrafficRestriction(prompt="W")
        assert restriction.prompt_description == "不限行"

    def test_prompt_description_odd(self) -> None:
        """测试单号限行"""
        restriction = TrafficRestriction(prompt="S")
        assert restriction.prompt_description == "单号限行"

    def test_prompt_description_even(self) -> None:
        """测试双号限行"""
        restriction = TrafficRestriction(prompt="D")
        assert restriction.prompt_description == "双号限行"

    def test_prompt_description_numbers(self) -> None:
        """测试尾号限行"""
        restriction = TrafficRestriction(prompt="27")
        assert restriction.prompt_description == "限行尾号2、7"

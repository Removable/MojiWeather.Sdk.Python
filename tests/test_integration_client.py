"""集成测试"""

import httpx

from mojiweather.client import MojiWeatherClient
from mojiweather.config import MojiWeatherOptions, RetryOptions
from mojiweather.location import LocationQuery
from mojiweather.models.common import ApiResponse
from mojiweather.models.weather import BriefCondition, BriefConditionData


def test_client_weather_brief_condition_integration() -> None:
    """客户端到服务的完整链路测试"""
    data = BriefConditionData(condition=BriefCondition(condition="晴", temp="25"))
    api_response = ApiResponse.success(data)

    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=api_response.model_dump(by_alias=True))

    options = MojiWeatherOptions(app_code="test-app-code-12345", retry=RetryOptions(max_retries=0))
    client = MojiWeatherClient(options)
    client._http_client._client = httpx.Client(transport=httpx.MockTransport(handler))

    location = LocationQuery.from_coordinates(39.9, 116.4)
    response = client.weather.get_brief_condition(location)

    assert response.is_success is True
    assert response.data is not None
    assert response.data.condition is not None
    assert response.data.condition.temperature == "25"

    client.close()

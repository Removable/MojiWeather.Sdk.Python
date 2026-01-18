"""
墨迹天气 SDK 基础使用示例
"""

import asyncio

from mojiweather import (
    LocationQuery,
    MojiWeatherClient,
    MojiWeatherOptions,
    SubscriptionTier,
    SubscriptionTierNotSupportedException,
)


def sync_example() -> None:
    """同步使用示例"""
    print("=== 同步示例 ===\n")

    # 创建客户端
    options = MojiWeatherOptions(
        app_code="your-appcode-from-aliyun",
        tier=SubscriptionTier.TRIAL,  # 根据你的订阅级别修改
    )

    with MojiWeatherClient(options) as client:
        # 通过经纬度查询 (北京)
        location = LocationQuery.from_coordinates(39.9042, 116.4074)

        # 获取精简天气实况
        result = client.weather.get_brief_condition(location)

        if result.is_success and result.data and result.data.condition:
            cond = result.data.condition
            print(f"城市: {result.data.city.name if result.data.city else '未知'}")
            print(f"天气: {cond.condition}")
            print(f"温度: {cond.temperature}°C")
            print(f"湿度: {cond.humidity}%")
            print(f"风向: {cond.wind_direction}")
            print(f"风级: {cond.wind_level}级")
        else:
            print(f"获取天气失败: {result.message}")

        print()

        # 获取精简 AQI
        aqi_result = client.air_quality.get_brief_aqi(location)

        if aqi_result.is_success and aqi_result.data and aqi_result.data.aqi:
            aqi = aqi_result.data.aqi
            print(f"空气质量指数: {aqi.value}")
            print(f"城市: {aqi.city_name}")
        else:
            print(f"获取 AQI 失败: {aqi_result.message}")

        print()

        # 获取 3 天预报
        forecast_result = client.forecast.get_brief_forecast_3days(location)

        if forecast_result.is_success and forecast_result.data and forecast_result.data.forecasts:
            print("未来 3 天天气预报:")
            for forecast in forecast_result.data.forecasts:
                print(
                    f"  {forecast.predict_date}: {forecast.condition_day}/{forecast.condition_night}, "
                    f"{forecast.temp_night}~{forecast.temp_day}°C"
                )


async def async_example() -> None:
    """异步使用示例"""
    print("\n=== 异步示例 ===\n")

    options = MojiWeatherOptions(
        app_code="your-appcode-from-aliyun",
        tier=SubscriptionTier.PROFESSIONAL,
    )

    async with MojiWeatherClient(options) as client:
        location = LocationQuery.from_coordinates(39.9042, 116.4074)

        # 并发获取多个数据
        weather_task = client.weather.get_detailed_condition_async(location)
        forecast_task = client.forecast.get_forecast_24hours_async(location)

        weather_result, forecast_result = await asyncio.gather(weather_task, forecast_task)

        if weather_result.is_success and weather_result.data and weather_result.data.condition:
            cond = weather_result.data.condition
            print(f"详细天气: {cond.condition}, {cond.temperature}°C")
            print(f"体感温度: {cond.real_feel}°C")
            print(f"提示: {cond.tips}")

        if forecast_result.is_success and forecast_result.data and forecast_result.data.forecasts:
            print("\n24小时预报 (前5小时):")
            for forecast in forecast_result.data.forecasts[:5]:
                print(f"  {forecast.hour}:00 - {forecast.condition}, {forecast.temp}°C")


def city_id_example() -> None:
    """城市ID查询示例"""
    print("\n=== 城市ID查询示例 ===\n")

    options = MojiWeatherOptions(
        app_code="your-appcode-from-aliyun",
        tier=SubscriptionTier.TRIAL,
    )

    with MojiWeatherClient(options) as client:
        # 通过城市ID查询 (北京: 101010100)
        location = LocationQuery.from_city_id(101010100)

        result = client.weather.get_brief_condition(location)

        if result.is_success and result.data and result.data.condition:
            print(f"城市ID查询结果: {result.data.condition.condition}, {result.data.condition.temperature}°C")


def tier_check_example() -> None:
    """订阅级别检查示例"""
    print("\n=== 订阅级别检查示例 ===\n")

    # 使用试用版尝试调用专业版接口
    options = MojiWeatherOptions(
        app_code="your-appcode-from-aliyun",
        tier=SubscriptionTier.TRIAL,
    )

    with MojiWeatherClient(options) as client:
        location = LocationQuery.from_coordinates(39.9042, 116.4074)

        try:
            # 详细实况需要专业版
            client.weather.get_detailed_condition(location)
        except SubscriptionTierNotSupportedException as e:
            print(f"订阅级别不足: {e}")
            print(f"  当前级别: {e.current_tier.value}")
            print(f"  需要级别: {[t.value for t in e.required_tiers]}")


if __name__ == "__main__":
    # 注意: 运行此示例前请替换 app_code 为你的真实 AppCode

    # sync_example()
    # asyncio.run(async_example())
    # city_id_example()
    # tier_check_example()

    print("请取消注释上面的示例函数来运行")
    print("注意: 需要替换 app_code 为你的真实阿里云 API 市场 AppCode")

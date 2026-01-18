# MojiWeather.Sdk.Python

[![Python](https://img.shields.io/badge/Python-3.12+-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

墨迹天气 API 的 Python SDK，用于访问阿里云 API 市场的墨迹天气服务。

[English](#english) | [中文](#中文)

---

## 中文

### 功能特性

- 🌤️ **天气实况** - 获取精简/详细天气实况
- 📅 **天气预报** - 支持 3/6/15 天预报、24 小时和短时预报
- 🌫️ **空气质量** - AQI 指数、污染物数据、5 天预报
- ⚠️ **天气预警** - 实时天气预警信息
- 🏃 **生活指数** - 穿衣、运动、洗车等生活指数
- 🚗 **限行数据** - 城市车辆限行信息
- ⏱️ **短时预报** - 仅支持经纬度查询（专业版）
- 🔄 **同步/异步** - 同时支持同步和异步 API

### 安装

```bash
pip install mojiweather-sdk
```

或使用 uv:

```bash
uv add mojiweather-sdk
```

### 快速开始

```python
from mojiweather import MojiWeatherClient, MojiWeatherOptions, SubscriptionTier, LocationQuery

# 创建客户端
options = MojiWeatherOptions(
    app_code="your-appcode-from-aliyun",
    tier=SubscriptionTier.PROFESSIONAL,
)

with MojiWeatherClient(options) as client:
    # 通过经纬度查询
    location = LocationQuery.from_coordinates(39.9042, 116.4074)
    
    # 获取天气实况
    result = client.weather.get_brief_condition(location)
    
    if result.is_success and result.data and result.data.condition:
        cond = result.data.condition
        print(f"{cond.condition}, {cond.temperature}°C")
```

### 异步使用

```python
import asyncio
from mojiweather import MojiWeatherClient, MojiWeatherOptions, SubscriptionTier, LocationQuery

async def main():
    options = MojiWeatherOptions(
        app_code="your-appcode-from-aliyun",
        tier=SubscriptionTier.PROFESSIONAL,
    )
    
    async with MojiWeatherClient(options) as client:
        location = LocationQuery.from_coordinates(39.9042, 116.4074)
        result = await client.weather.get_brief_condition_async(location)
        
        if result.is_success:
            print(result.data.condition.condition)

asyncio.run(main())
```

### API 参考

#### 位置查询

```python
# 经纬度查询
location = LocationQuery.from_coordinates(39.9042, 116.4074)

# 城市ID查询
location = LocationQuery.from_city_id(101010100)
```

#### 可用服务

| 服务 | 属性 | 描述 |
|------|------|------|
| Weather | `client.weather` | 天气实况 |
| Forecast | `client.forecast` | 天气预报 |
| AirQuality | `client.air_quality` | 空气质量 |
| Alert | `client.alert` | 天气预警 |
| LiveIndex | `client.live_index` | 生活指数 |
| Traffic | `client.traffic` | 限行数据 |

#### 订阅级别

> 订阅级别相互独立，仅可访问对应级别的接口。

| 级别 | 枚举值 | 可用功能 |
|------|--------|----------|
| 试用版 | `SubscriptionTier.TRIAL` | 精简实况、精简AQI、3天预报 |
| PM2.5版 | `SubscriptionTier.PM25` | + 详细AQI、6天预报、预警、限行 |
| 基础版 | `SubscriptionTier.BASIC` | 详细实况（仅CityID）、详细AQI、6天预报、预警、限行 |
| 专业版 | `SubscriptionTier.PROFESSIONAL` | + 详细实况、15天预报、24小时、短时预报、生活指数 |

### 错误处理

```python
from mojiweather import (
    MojiWeatherClient,
    MojiWeatherOptions,
    SubscriptionTier,
    LocationQuery,
    AuthenticationException,
    ApiException,
    SubscriptionTierNotSupportedException,
)

try:
    result = client.weather.get_detailed_condition(location)
    
    if not result.is_success:
        print(f"API Error: {result.code} - {result.message}")
        
except AuthenticationException as e:
    print(f"Auth Error: {e}")
except SubscriptionTierNotSupportedException as e:
    print(f"Tier Error: {e}")
    print(f"Current tier: {e.current_tier}, Required: {e.required_tiers}")
except ApiException as e:
    print(f"API Exception: {e}, Status: {e.status_code}")
```

### 配置选项

```python
from mojiweather import MojiWeatherOptions, SubscriptionTier, RetryOptions

options = MojiWeatherOptions(
    app_code="your-appcode",
    tier=SubscriptionTier.PROFESSIONAL,
    use_https=True,  # 使用 HTTPS
    timeout=30.0,    # 请求超时 (秒)
    retry=RetryOptions(
        max_retries=3,
        initial_delay=0.5,
        backoff_multiplier=2.0,
    ),
)
```

### 示例项目

查看 `examples/` 目录获取完整示例。

---

## English

### Features

- 🌤️ **Current Weather** - Brief and detailed weather conditions
- 📅 **Weather Forecast** - 3/6/15 day forecasts, 24-hour and short-term forecasts
- 🌫️ **Air Quality** - AQI index, pollutant data, 5-day forecast
- ⚠️ **Weather Alerts** - Real-time weather warnings
- 🏃 **Living Index** - Clothing, sports, car washing indices
- 🚗 **Traffic Restrictions** - City vehicle restriction information
- ⏱️ **Short-Term Forecast** - Coordinates-only (Professional tier)
- 🔄 **Sync/Async** - Both synchronous and asynchronous APIs

### Installation

```bash
pip install mojiweather-sdk
```

### Quick Start

```python
from mojiweather import MojiWeatherClient, MojiWeatherOptions, SubscriptionTier, LocationQuery

options = MojiWeatherOptions(
    app_code="your-appcode-from-aliyun",
    tier=SubscriptionTier.PROFESSIONAL,
)

with MojiWeatherClient(options) as client:
    location = LocationQuery.from_coordinates(39.9042, 116.4074)
    result = client.weather.get_brief_condition(location)
    
    if result.is_success:
        print(f"{result.data.condition.condition}, {result.data.condition.temperature}°C")
```

### Requirements

- Python 3.12 or later
- Alibaba Cloud API Marketplace account with Moji Weather subscription

### License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### Links

- [阿里云 API 市场 - 墨迹天气](https://market.aliyun.com/products?k=%E5%A2%A8%E8%BF%B9%E5%A4%A9%E6%B0%94&scene=market)

"""pytest 配置"""

import pytest


@pytest.fixture
def sample_app_code() -> str:
    """示例 AppCode"""
    return "test-app-code-12345"


@pytest.fixture
def beijing_coordinates() -> tuple[float, float]:
    """北京经纬度"""
    return (39.9042, 116.4074)


@pytest.fixture
def beijing_city_id() -> int:
    """北京城市ID"""
    return 101010100

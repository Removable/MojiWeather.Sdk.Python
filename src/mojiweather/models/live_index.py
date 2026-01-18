"""生活指数模型"""

from __future__ import annotations

from pydantic import BaseModel, Field

from mojiweather.models.common import CityInfo


class LiveIndex(BaseModel):
    """生活指数"""

    code: int = 0
    """指数代码"""

    day: str | None = None
    """日期 (格式: yyyy-MM-dd)"""

    description: str | None = Field(default=None, alias="desc")
    """描述"""

    level: int = 0
    """等级"""

    name: str | None = None
    """指数名称"""

    status: str | None = None
    """状态"""

    update_time: str | None = Field(default=None, alias="updatetime")
    """更新时间 (格式: yyyy-MM-dd HH:mm:ss)"""


class LiveIndexData(BaseModel):
    """生活指数数据"""

    city: CityInfo | None = None
    """城市信息"""

    live_indexes: dict[str, list[LiveIndex]] | None = Field(default=None, alias="liveIndex")
    """生活指数列表 (按日期分组)"""

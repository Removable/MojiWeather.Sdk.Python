"""天气预警模型"""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field, computed_field

from mojiweather.models.common import CityInfo

# 防御指南映射表
_DEFENSE_GUIDE_MAP: dict[int, str] = {
    0: "无",
    1: "室内活动",
    2: "多做运动",
    3: "准备药品",
    4: "准备药品",
    5: "注意防晒",
    6: "防暑降温",
    7: "防寒保暖",
    8: "节约用水",
    9: "小心坠物",
    10: "关闭门窗",
    11: "加固门窗",
    12: "切断电源",
    13: "注意防火",
    14: "不用手机",
    15: "不戴耳机",
    16: "注意防护",
    17: "携带雨具",
    18: "小心驾驶",
    19: "关注路况",
    20: "公交出行",
    21: "地铁出行",
    22: "远离广告牌",
    23: "远离树木",
    24: "注意防滑",
    25: "减少污水排放",
    26: "不乱扔烟头",
    27: "轮渡停航",
    28: "船舶回港",
    29: "船舶固锚",
    30: "多喝热水",
    31: "佩戴口罩",
    32: "减少出行",
    33: "补充水分",
    34: "小心航行",
}


def _convert_defense_ids(defense_ids: str | None) -> list[str] | None:
    """将防御指南ID字符串转换为描述列表"""
    if not defense_ids:
        return None

    descriptions = []
    for id_str in defense_ids.split(","):
        id_str = id_str.strip()
        if id_str.isdigit():
            defense_id = int(id_str)
            if defense_id in _DEFENSE_GUIDE_MAP:
                descriptions.append(_DEFENSE_GUIDE_MAP[defense_id])

    return descriptions if descriptions else None


class WeatherAlert(BaseModel):
    """天气预警"""

    content: str | None = None
    """预警内容"""

    info_id: int | None = Field(default=None, alias="infoid")
    """预警ID (提供了预警图标供参考,ID对应预警图标编号)"""

    level: str | None = None
    """预警等级"""

    name: str | None = None
    """预警名称"""

    publish_time_str: str | None = Field(default=None, alias="pub_time")
    """发布时间 (格式: yyyy-MM-dd HH:mm:ss)"""

    title: str | None = None
    """预警标题"""

    update_time_str: str | None = Field(default=None, alias="update_time")
    """更新时间 (格式: yyyy-MM-dd HH:mm:ss)"""

    type: str | None = None
    """预警类型"""

    land_defense_id: str | None = Field(default=None, alias="land_defense_id")
    """陆地防御指南ID序号"""

    port_defense_id: str | None = Field(default=None, alias="port_defense_id")
    """港口防御指南ID序号"""

    @computed_field
    @property
    def publish_time(self) -> datetime | None:
        """发布时间"""
        if self.publish_time_str:
            try:
                return datetime.strptime(self.publish_time_str, "%Y-%m-%d %H:%M:%S")
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def update_time(self) -> datetime | None:
        """更新时间"""
        if self.update_time_str:
            try:
                return datetime.strptime(self.update_time_str, "%Y-%m-%d %H:%M:%S")
            except ValueError:
                return None
        return None

    @computed_field
    @property
    def land_defense_description(self) -> list[str] | None:
        """陆地防御指南描述"""
        return _convert_defense_ids(self.land_defense_id)

    @computed_field
    @property
    def port_defense_description(self) -> list[str] | None:
        """港口防御指南描述"""
        return _convert_defense_ids(self.port_defense_id)


class WeatherAlertData(BaseModel):
    """天气预警数据"""

    city: CityInfo | None = None
    """城市信息"""

    alerts: list[WeatherAlert] | None = Field(default=None, alias="alert")
    """预警列表 (晴天等无预警天气时为空)"""

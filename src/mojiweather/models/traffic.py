"""限行数据模型"""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, computed_field

from mojiweather.models.common import CityInfo


class TrafficRestriction(BaseModel):
    """车辆限行信息"""

    date: datetime | None = None
    """日期"""

    prompt: str | None = None
    """限行尾号 (W表示当天不限行，S表示单号限行，D表示双号限行，27表示限行的尾号是2和7)"""

    @computed_field
    @property
    def prompt_description(self) -> str | None:
        """限行描述"""
        if self.prompt is None:
            return None

        if self.prompt == "W":
            return "不限行"
        elif self.prompt == "S":
            return "单号限行"
        elif self.prompt == "D":
            return "双号限行"
        elif self.prompt.isdigit():
            chars = list(self.prompt)
            return f"限行尾号{'、'.join(chars)}"
        return self.prompt


class TrafficRestrictionData(BaseModel):
    """限行数据"""

    city: CityInfo | None = None
    """城市信息"""

    limit: list[TrafficRestriction] | None = None
    """限行信息"""

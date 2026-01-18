"""通用模型"""

from __future__ import annotations

from pydantic import BaseModel, Field


class CityInfo(BaseModel):
    """城市信息"""

    city_id: int = Field(alias="cityId")
    """城市ID"""

    country_name: str | None = Field(default=None, alias="counname")
    """国家名称"""

    iana_timezone: str | None = Field(default=None, alias="ianatimezone")
    """IANA标准时区名称"""

    name: str | None = None
    """城市名称"""

    province_name: str | None = Field(default=None, alias="pname")
    """省份名称"""

    timezone: str | None = None
    """时区，相对于UTC时区的偏移量"""

    secondary_name: str | None = Field(default=None, alias="secondaryname")
    """上级城市名称"""


class ResponseContext(BaseModel):
    """响应上下文"""

    code: int = Field(alias="c")
    """状态码"""

    description: str | None = Field(default=None, alias="p")
    """状态描述"""


class ApiResponse[T](BaseModel):
    """API 响应"""

    code: int
    """响应状态码 (0 表示成功)"""

    message: str | None = Field(default=None, alias="msg")
    """响应消息"""

    data: T | None = None
    """响应数据"""

    response_context: ResponseContext | None = Field(default=None, alias="rc")
    """响应上下文"""

    @property
    def is_success(self) -> bool:
        """是否成功"""
        return self.code == 0

    @classmethod
    def success(cls, data: T, message: str | None = None) -> ApiResponse[T]:
        """创建成功响应"""
        return cls(code=0, msg=message or "Success", data=data)

    @classmethod
    def failure(cls, code: int, message: str) -> ApiResponse[T]:
        """创建失败响应"""
        return cls(code=code, msg=message, data=None)

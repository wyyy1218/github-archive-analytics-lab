from pydantic import BaseModel, EmailStr, Field, field_validator
from datetime import datetime
from typing import Optional

# 1. 用户注册时发送给后端的请求体
class LabUserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=72)
    bio: Optional[str] = None

    user_type: str = Field(default="individual")
    
    @field_validator('user_type')
    @classmethod
    def normalize_user_type(cls, v):
        """确保 user_type 是小写"""
        return v.lower() if v else "individual"

# 2. 注册成功后返回给前端的信息 (不含密码哈希！)
class LabUserOut(BaseModel):
    username: str
    email: str
    user_type: str
    role: str  # 添加 role 字段，确保返回小写值
    created_at: datetime

    @field_validator('role', mode='before')
    @classmethod
    def normalize_role(cls, v):
        """确保 role 是小写字符串：user, admin, organization"""
        if v is None:
            return "user"
        # 如果是枚举对象，获取其值
        if hasattr(v, 'value'):
            role_str = str(v.value).lower()
        else:
            role_str = str(v).lower()
        
        # 统一映射
        role_mapping = {
            'user': 'user',
            'admin': 'admin',
            'organization': 'organization',
            'org': 'organization'
        }
        return role_mapping.get(role_str, 'user')
    
    @field_validator('user_type', mode='before')
    @classmethod
    def normalize_user_type(cls, v):
        """确保 user_type 是小写"""
        return v.lower() if v else "individual"

    class Config:
        from_attributes = True # 允许从 SQLAlchemy 模型直接转化
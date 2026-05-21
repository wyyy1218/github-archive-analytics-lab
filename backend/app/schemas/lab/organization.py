"""
Lab 组织管理相关的 Pydantic Schemas
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class LabOrganizationCreate(BaseModel):
    """创建组织的请求体"""
    org_name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    billing_email: Optional[str] = Field(None, max_length=150)


class LabOrganizationUpdate(BaseModel):
    """更新组织的请求体"""
    description: Optional[str] = Field(None, max_length=500)
    billing_email: Optional[str] = Field(None, max_length=150)


class LabOrganizationOut(BaseModel):
    """组织信息输出"""
    org_name: str
    owner_user: str
    description: Optional[str]
    billing_email: Optional[str]
    
    class Config:
        from_attributes = True


class LabOrgMemberAdd(BaseModel):
    """添加组织成员的请求体"""
    username: str = Field(..., min_length=1, max_length=100)
    role: str = Field(default="member", description="member, admin, owner")


class LabOrgMemberOut(BaseModel):
    """组织成员信息输出"""
    org_name: str
    username: str
    role: str
    
    class Config:
        from_attributes = True


class LabTeamCreate(BaseModel):
    """创建团队的请求体"""
    team_name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=255)


class LabTeamOut(BaseModel):
    """团队信息输出"""
    org_name: str
    team_name: str
    description: Optional[str]
    
    class Config:
        from_attributes = True


class LabTeamMemberAdd(BaseModel):
    """添加团队成员的请求体"""
    username: str = Field(..., min_length=1, max_length=100)


class LabTeamMemberOut(BaseModel):
    """团队成员信息输出"""
    org_name: str
    team_name: str
    username: str
    
    class Config:
        from_attributes = True


class LabOrganizationDetail(LabOrganizationOut):
    """组织详细信息（包含成员和团队）"""
    members: List[LabOrgMemberOut] = []
    teams: List[LabTeamOut] = []




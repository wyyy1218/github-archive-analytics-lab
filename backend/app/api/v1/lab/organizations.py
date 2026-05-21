"""
Lab 组织管理 API
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_lab_db
from app.core.dependencies import get_current_active_user
from app.models.lab.lab_models import (
    LabUser, LabOrganization, LabOrgMember, LabTeam, LabTeamMember
)
from app.schemas.lab.organization import (
    LabOrganizationCreate, LabOrganizationUpdate, LabOrganizationOut,
    LabOrganizationDetail, LabOrgMemberAdd, LabOrgMemberOut,
    LabTeamCreate, LabTeamOut, LabTeamMemberAdd, LabTeamMemberOut
)

router = APIRouter()


# ========== 组织管理 ==========

@router.post("/", response_model=LabOrganizationOut, status_code=status.HTTP_201_CREATED)
def create_organization(
    org_in: LabOrganizationCreate,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """创建组织（只有 organization 角色可以创建）"""
    # 正确处理枚举值：UserRole.ORG.value 是 "organization"
    if hasattr(current_user.role, 'value'):
        user_role = current_user.role.value.lower()
    else:
        user_role = str(current_user.role).lower()
    
    # 兼容处理：如果 role 是 "org"，也认为是 organization
    if user_role == 'org':
        user_role = 'organization'
    
    if user_role != 'organization':
        raise HTTPException(
            status_code=403, 
            detail=f"Only organization role can create organizations. Current role: {user_role}"
        )
    
    # 检查组织名是否已存在
    existing = db.query(LabOrganization).filter(LabOrganization.org_name == org_in.org_name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Organization name already exists")
    
    # 创建组织
    org = LabOrganization(
        org_name=org_in.org_name,
        owner_user=current_user.username,
        description=org_in.description,
        billing_email=org_in.billing_email
    )
    db.add(org)
    # 先 flush 确保组织记录写入数据库，这样外键约束才能通过
    db.flush()
    
    # 自动将创建者添加为 owner 成员
    member = LabOrgMember(
        org_name=org_in.org_name,
        username=current_user.username,
        role='owner'
    )
    db.add(member)
    
    db.commit()
    db.refresh(org)
    return org


@router.get("/", response_model=List[LabOrganizationOut])
def list_my_organizations(
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取我创建的组织列表（organization 角色）"""
    # 正确处理枚举值：UserRole.ORG.value 是 "organization"
    if hasattr(current_user.role, 'value'):
        user_role = current_user.role.value.lower()
    elif hasattr(current_user.role, 'name'):
        # 如果是枚举对象但没有 value 属性，尝试使用 name
        role_name = current_user.role.name.lower()
        if role_name == 'org':
            user_role = 'organization'
        else:
            user_role = role_name
    else:
        user_role = str(current_user.role).lower()
    
    # 兼容处理：如果 role 是 "org"，也认为是 organization
    if user_role == 'org':
        user_role = 'organization'
    
    # 调试：打印实际角色值
    print(f"DEBUG: User {current_user.username}, role type: {type(current_user.role)}, role value: {user_role}")
    
    if user_role != 'organization':
        raise HTTPException(
            status_code=403, 
            detail=f"Only organization role can view organizations. Current role: {user_role}, role type: {type(current_user.role)}"
        )
    
    orgs = db.query(LabOrganization).filter(
        LabOrganization.owner_user == current_user.username
    ).all()
    return orgs


@router.get("/{org_name}", response_model=LabOrganizationDetail)
def get_organization_detail(
    org_name: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取组织详情（组织成员或 admin 可查看）"""
    org = db.query(LabOrganization).filter(LabOrganization.org_name == org_name).first()
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    
    # 正确处理枚举值：UserRole.ORG.value 是 "organization"
    if hasattr(current_user.role, 'value'):
        user_role = current_user.role.value.lower()
    else:
        user_role = str(current_user.role).lower()
    # 兼容处理：如果 role 是 "org"，也认为是 organization
    if user_role == 'org':
        user_role = 'organization'
    
    # 检查是否是组织成员或 admin
    if user_role != 'admin':
        is_member = db.query(LabOrgMember).filter(
            LabOrgMember.org_name == org_name,
            LabOrgMember.username == current_user.username
        ).first()
        if not is_member:
            raise HTTPException(status_code=403, detail="Not a member of this organization")
    
    # 获取成员列表
    members = db.query(LabOrgMember).filter(LabOrgMember.org_name == org_name).all()
    
    # 获取团队列表
    teams = db.query(LabTeam).filter(LabTeam.org_name == org_name).all()
    
    return {
        **org.__dict__,
        'members': members,
        'teams': teams
    }


@router.patch("/{org_name}", response_model=LabOrganizationOut)
def update_organization(
    org_name: str,
    org_in: LabOrganizationUpdate,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """更新组织信息（仅 owner 或 admin 可操作）"""
    org = db.query(LabOrganization).filter(LabOrganization.org_name == org_name).first()
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    
    # 正确处理枚举值：UserRole.ORG.value 是 "organization"
    if hasattr(current_user.role, 'value'):
        user_role = current_user.role.value.lower()
    else:
        user_role = str(current_user.role).lower()
    # 兼容处理：如果 role 是 "org"，也认为是 organization
    if user_role == 'org':
        user_role = 'organization'
    
    # 检查权限：只有 owner 或 admin 可以更新
    if user_role != 'admin':
        if org.owner_user != current_user.username:
            raise HTTPException(status_code=403, detail="Only organization owner can update")
    
    # 更新字段
    if org_in.description is not None:
        org.description = org_in.description
    if org_in.billing_email is not None:
        org.billing_email = org_in.billing_email
    
    db.commit()
    db.refresh(org)
    return org


# ========== 组织成员管理 ==========

@router.post("/{org_name}/members", response_model=LabOrgMemberOut, status_code=status.HTTP_201_CREATED)
def add_org_member(
    org_name: str,
    member_in: LabOrgMemberAdd,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """添加组织成员（仅 owner 或 admin 可操作）"""
    org = db.query(LabOrganization).filter(LabOrganization.org_name == org_name).first()
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    
    # 正确处理枚举值：UserRole.ORG.value 是 "organization"
    if hasattr(current_user.role, 'value'):
        user_role = current_user.role.value.lower()
    else:
        user_role = str(current_user.role).lower()
    # 兼容处理：如果 role 是 "org"，也认为是 organization
    if user_role == 'org':
        user_role = 'organization'
    
    # 检查权限
    if user_role != 'admin':
        if org.owner_user != current_user.username:
            raise HTTPException(status_code=403, detail="Only organization owner can add members")
    
    # 检查用户是否存在
    user = db.query(LabUser).filter(LabUser.username == member_in.username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # 检查是否已经是成员
    existing = db.query(LabOrgMember).filter(
        LabOrgMember.org_name == org_name,
        LabOrgMember.username == member_in.username
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="User is already a member")
    
    member = LabOrgMember(
        org_name=org_name,
        username=member_in.username,
        role=member_in.role
    )
    db.add(member)
    db.commit()
    db.refresh(member)
    return member


@router.get("/{org_name}/members", response_model=List[LabOrgMemberOut])
def list_org_members(
    org_name: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取组织成员列表（组织成员或 admin 可查看）"""
    org = db.query(LabOrganization).filter(LabOrganization.org_name == org_name).first()
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    
    # 正确处理枚举值：UserRole.ORG.value 是 "organization"
    if hasattr(current_user.role, 'value'):
        user_role = current_user.role.value.lower()
    else:
        user_role = str(current_user.role).lower()
    # 兼容处理：如果 role 是 "org"，也认为是 organization
    if user_role == 'org':
        user_role = 'organization'
    
    if user_role != 'admin':
        is_member = db.query(LabOrgMember).filter(
            LabOrgMember.org_name == org_name,
            LabOrgMember.username == current_user.username
        ).first()
        if not is_member:
            raise HTTPException(status_code=403, detail="Not a member of this organization")
    
    members = db.query(LabOrgMember).filter(LabOrgMember.org_name == org_name).all()
    return members


@router.delete("/{org_name}/members/{username}", status_code=status.HTTP_204_NO_CONTENT)
def remove_org_member(
    org_name: str,
    username: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """移除组织成员（仅 owner 或 admin 可操作）"""
    org = db.query(LabOrganization).filter(LabOrganization.org_name == org_name).first()
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    
    # 正确处理枚举值：UserRole.ORG.value 是 "organization"
    if hasattr(current_user.role, 'value'):
        user_role = current_user.role.value.lower()
    else:
        user_role = str(current_user.role).lower()
    # 兼容处理：如果 role 是 "org"，也认为是 organization
    if user_role == 'org':
        user_role = 'organization'
    
    # 检查权限
    if user_role != 'admin':
        if org.owner_user != current_user.username:
            raise HTTPException(status_code=403, detail="Only organization owner can remove members")
    
    member = db.query(LabOrgMember).filter(
        LabOrgMember.org_name == org_name,
        LabOrgMember.username == username
    ).first()
    
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    
    # 不能移除 owner
    if member.role == 'owner':
        raise HTTPException(status_code=400, detail="Cannot remove organization owner")
    
    db.delete(member)
    db.commit()
    return None


# ========== 团队管理 ==========

@router.post("/{org_name}/teams", response_model=LabTeamOut, status_code=status.HTTP_201_CREATED)
def create_team(
    org_name: str,
    team_in: LabTeamCreate,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """创建团队（仅 owner 或 admin 可操作）"""
    org = db.query(LabOrganization).filter(LabOrganization.org_name == org_name).first()
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    
    # 正确处理枚举值：UserRole.ORG.value 是 "organization"
    if hasattr(current_user.role, 'value'):
        user_role = current_user.role.value.lower()
    else:
        user_role = str(current_user.role).lower()
    # 兼容处理：如果 role 是 "org"，也认为是 organization
    if user_role == 'org':
        user_role = 'organization'
    
    # 检查权限
    if user_role != 'admin':
        if org.owner_user != current_user.username:
            raise HTTPException(status_code=403, detail="Only organization owner can create teams")
    
    # 检查团队名是否已存在
    existing = db.query(LabTeam).filter(
        LabTeam.org_name == org_name,
        LabTeam.team_name == team_in.team_name
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Team name already exists")
    
    team = LabTeam(
        org_name=org_name,
        team_name=team_in.team_name,
        description=team_in.description
    )
    db.add(team)
    db.commit()
    db.refresh(team)
    return team


@router.get("/{org_name}/teams", response_model=List[LabTeamOut])
def list_teams(
    org_name: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取团队列表（组织成员或 admin 可查看）"""
    org = db.query(LabOrganization).filter(LabOrganization.org_name == org_name).first()
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    
    # 正确处理枚举值：UserRole.ORG.value 是 "organization"
    if hasattr(current_user.role, 'value'):
        user_role = current_user.role.value.lower()
    else:
        user_role = str(current_user.role).lower()
    # 兼容处理：如果 role 是 "org"，也认为是 organization
    if user_role == 'org':
        user_role = 'organization'
    
    if user_role != 'admin':
        is_member = db.query(LabOrgMember).filter(
            LabOrgMember.org_name == org_name,
            LabOrgMember.username == current_user.username
        ).first()
        if not is_member:
            raise HTTPException(status_code=403, detail="Not a member of this organization")
    
    teams = db.query(LabTeam).filter(LabTeam.org_name == org_name).all()
    return teams


@router.post("/{org_name}/teams/{team_name}/members", response_model=LabTeamMemberOut, status_code=status.HTTP_201_CREATED)
def add_team_member(
    org_name: str,
    team_name: str,
    member_in: LabTeamMemberAdd,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """添加团队成员（仅 owner 或 admin 可操作）"""
    team = db.query(LabTeam).filter(
        LabTeam.org_name == org_name,
        LabTeam.team_name == team_name
    ).first()
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    
    org = db.query(LabOrganization).filter(LabOrganization.org_name == org_name).first()
    # 正确处理枚举值：UserRole.ORG.value 是 "organization"
    if hasattr(current_user.role, 'value'):
        user_role = current_user.role.value.lower()
    else:
        user_role = str(current_user.role).lower()
    # 兼容处理：如果 role 是 "org"，也认为是 organization
    if user_role == 'org':
        user_role = 'organization'
    
    # 检查权限
    if user_role != 'admin':
        if org.owner_user != current_user.username:
            raise HTTPException(status_code=403, detail="Only organization owner can add team members")
    
    # 检查用户是否是组织成员
    org_member = db.query(LabOrgMember).filter(
        LabOrgMember.org_name == org_name,
        LabOrgMember.username == member_in.username
    ).first()
    if not org_member:
        raise HTTPException(status_code=400, detail="User must be an organization member first")
    
    # 检查是否已经是团队成员
    existing = db.query(LabTeamMember).filter(
        LabTeamMember.org_name == org_name,
        LabTeamMember.team_name == team_name,
        LabTeamMember.username == member_in.username
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="User is already a team member")
    
    team_member = LabTeamMember(
        org_name=org_name,
        team_name=team_name,
        username=member_in.username
    )
    db.add(team_member)
    db.commit()
    db.refresh(team_member)
    return team_member


@router.get("/{org_name}/teams/{team_name}/members", response_model=List[LabTeamMemberOut])
def list_team_members(
    org_name: str,
    team_name: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取团队成员列表（组织成员或 admin 可查看）"""
    team = db.query(LabTeam).filter(
        LabTeam.org_name == org_name,
        LabTeam.team_name == team_name
    ).first()
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    
    # 正确处理枚举值：UserRole.ORG.value 是 "organization"
    if hasattr(current_user.role, 'value'):
        user_role = current_user.role.value.lower()
    else:
        user_role = str(current_user.role).lower()
    # 兼容处理：如果 role 是 "org"，也认为是 organization
    if user_role == 'org':
        user_role = 'organization'
    
    if user_role != 'admin':
        is_member = db.query(LabOrgMember).filter(
            LabOrgMember.org_name == org_name,
            LabOrgMember.username == current_user.username
        ).first()
        if not is_member:
            raise HTTPException(status_code=403, detail="Not a member of this organization")
    
    members = db.query(LabTeamMember).filter(
        LabTeamMember.org_name == org_name,
        LabTeamMember.team_name == team_name
    ).all()
    return members


@router.delete("/{org_name}/teams/{team_name}/members/{username}", status_code=status.HTTP_204_NO_CONTENT)
def remove_team_member(
    org_name: str,
    team_name: str,
    username: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """移除团队成员（仅 owner 或 admin 可操作）"""
    team = db.query(LabTeam).filter(
        LabTeam.org_name == org_name,
        LabTeam.team_name == team_name
    ).first()
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    
    org = db.query(LabOrganization).filter(LabOrganization.org_name == org_name).first()
    # 正确处理枚举值：UserRole.ORG.value 是 "organization"
    if hasattr(current_user.role, 'value'):
        user_role = current_user.role.value.lower()
    else:
        user_role = str(current_user.role).lower()
    # 兼容处理：如果 role 是 "org"，也认为是 organization
    if user_role == 'org':
        user_role = 'organization'
    
    # 检查权限
    if user_role != 'admin':
        if org.owner_user != current_user.username:
            raise HTTPException(status_code=403, detail="Only organization owner can remove team members")
    
    team_member = db.query(LabTeamMember).filter(
        LabTeamMember.org_name == org_name,
        LabTeamMember.team_name == team_name,
        LabTeamMember.username == username
    ).first()
    
    if not team_member:
        raise HTTPException(status_code=404, detail="Team member not found")
    
    db.delete(team_member)
    db.commit()
    return None


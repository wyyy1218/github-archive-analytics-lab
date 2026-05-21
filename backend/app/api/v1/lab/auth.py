from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_lab_db
from app.models.lab.lab_models import LabUser, LabAuditLog
from app.schemas.lab.user import LabUserCreate, LabUserOut
from app.core.security import get_password_hash, verify_password, create_access_token
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from jose import JWTError, jwt
from app.core.config import settings

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/lab/auth/login")

@router.post("/register", response_model=LabUserOut, status_code=status.HTTP_201_CREATED)
def register_lab_user(
    user_in: LabUserCreate, 
    db: Session = Depends(get_lab_db) # 注意：这里使用 get_lab_db 连接新库
):
    # 1. 检查用户是否已存在
    existing_user = db.query(LabUser).filter(LabUser.username == user_in.username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    existing_email = db.query(LabUser).filter(LabUser.email == user_in.email).first()
    if existing_email:
        raise HTTPException(status_code=400, detail="Email already registered")

    # 2. 核心安全步骤：对密码进行哈希处理
    # 确保 role 值统一为小写：user, admin, organization
    db_role = "user"
    if user_in.user_type == "bot":
        db_role = "admin"
    elif user_in.user_type == "organization":
        db_role = "organization"
    
    # 确保 user_type 也是小写
    normalized_user_type = user_in.user_type.lower() if user_in.user_type else "individual"
    
    hashed_password = get_password_hash(user_in.password)

    # 3. 创建数据库对象
    new_user = LabUser(
        username=user_in.username,
        email=user_in.email,
        password_hash=hashed_password, # 存储哈希值，不存明文
        bio=user_in.bio,
        role=db_role,
        user_type=normalized_user_type
    )

    # 4. 自动记录审计日志 (体现系统特色)
    audit_entry = LabAuditLog(
        operator=user_in.username,
        action="USER_REGISTER",
        target=f"User: {user_in.username}"
    )

    try:
        db.add(new_user)
        db.add(audit_entry) # 同时写入两个表
        db.commit()
        db.refresh(new_user)
        return new_user
    except Exception as e:
        db.rollback()
        # 打印具体错误到后端控制台方便调试
        print(f"Registration Error: {str(e)}")
        raise HTTPException(status_code=500, detail="Database error during registration")
    
@router.post("/login")
def login_lab_user(
    # OAuth2PasswordRequestForm 会自动解析 body 里的 username 和 password
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_lab_db)
):
    # 1. 查找用户
    user = db.query(LabUser).filter(LabUser.username == form_data.username).first()
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")

    # 2. 验证密码 (使用我们之前写的 bcrypt 校验函数)
    if not verify_password(form_data.password, user.password_hash):
        raise HTTPException(status_code=400, detail="Incorrect username or password")

    # 3. 生成 Token
    access_token = create_access_token(data={"sub": user.username, "role": user.role})

    # 4. 记录审计日志
    audit = LabAuditLog(operator=user.username, action="USER_LOGIN", target="System")
    db.add(audit)
    db.commit()

    # 5. 返回 Token (符合 OAuth2 标准格式)
    # 确保 role 返回值为小写字符串：user, admin, organization
    # 处理枚举对象：如果 user.role 是枚举，获取其值；否则直接使用字符串
    if hasattr(user.role, 'value'):
        # 枚举对象，获取实际值
        role_value = user.role.value.lower()
    else:
        # 字符串值，转为小写
        role_value = str(user.role).lower() if user.role else "user"
    
    # 统一映射：确保返回的是标准值
    role_mapping = {
        'user': 'user',
        'admin': 'admin',
        'organization': 'organization',
        'org': 'organization',  # 兼容旧值
        'userrole.user': 'user',  # 兼容可能的枚举名称
        'userrole.admin': 'admin',
        'userrole.org': 'organization'
    }
    role_value = role_mapping.get(role_value, 'user')  # 默认返回 'user'
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "role": role_value,
        "username": user.username
    }

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return username
    except JWTError:
        raise HTTPException(status_code=401, detail="Could not validate credentials")

# 示例：一个需要登录才能访问的接口
@router.get("/me")
def read_users_me(current_user: str = Depends(get_current_user)):
    return {"username": current_user, "status": "active"}
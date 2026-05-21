#from passlib.context import CryptContext
import bcrypt
from datetime import datetime, timedelta
from jose import jwt
from app.core.config import settings

#pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# 将明文密码转为哈希（存入数据库）
def get_password_hash(password: str) -> str:
    """使用 bcrypt 原生库生成哈希"""
    # 1. 将字符串转为字节流
    pwd_bytes = password.encode('utf-8')
    # 2. 生成盐 (Salt) 并哈希
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(pwd_bytes, salt)
    # 3. 转回字符串存入数据库
    return hashed.decode('utf-8')

# 验证登录密码
def verify_password(plain_password: str, hashed_password: str) -> bool:
    """验证明文密码与哈希值"""
    return bcrypt.checkpw(
        plain_password.encode('utf-8'), 
        hashed_password.encode('utf-8')
    )
def create_access_token(data: dict):
    """生成 JWT 访问令牌"""
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt
# app/api/v1/endpoints/users.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.models.user import User
from app.models.user_follow import UserFollow
from app.crud.crud_user import user_crud

router = APIRouter()

@router.get("/rank/velocity")
def read_velocity_rank(db: Session = Depends(get_db)):
    return user_crud.get_developer_velocity(db)

@router.get("/{login}/network")
def get_user_network(login: str, db: Session = Depends(get_db)):
    # 1. 查找目标用户
    user = db.query(User).filter(User.login == login).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # 2. 查询该用户关注了谁 (Following)
    following = db.query(User).join(
        UserFollow, User.user_id == UserFollow.followee_id
    ).filter(UserFollow.follower_id == user.user_id).limit(500).all()

    # 3. 查询谁关注了该用户 (Followers)
    followers = db.query(User).join(
        UserFollow, User.user_id == UserFollow.follower_id
    ).filter(UserFollow.followee_id == user.user_id).limit(500).all()

    return {
        "user": user.login,
        "following": [{"login": u.login, "avatar": u.avatar_url} for u in following],
        "followers": [{"login": u.login, "avatar": u.avatar_url} for u in followers]
    }
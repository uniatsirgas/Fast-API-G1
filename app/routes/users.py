from fastapi import APIRouter, HTTPException
from typing import Dict, List
from app.models.user import User, UserCreate, UserUpdate

router = APIRouter()

# "Base de datos" en memoria
_db: Dict[int, User] = {}
_seq_id = 0

def _next_id() -> int:
    global _seq_id
    _seq_id += 1
    return _seq_id

@router.post("", response_model=User, status_code=201)
def create_user(payload: UserCreate):
    # regla simple: username único
    if any(u.username.lower() == payload.username.lower() for u in _db.values()):
        raise HTTPException(status_code=409, detail="username already exists")
    uid = _next_id()
    user = User(id=uid, **payload.model_validate({}))
    _db[uid] = user
    return user

@router.get("", response_model=List[User])
def list_users():
    return list(_db.values())

@router.get("/{user_id}", response_model=User)
def get_user(user_id: int):
    user = _db.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    return user

@router.put("/{user_id}", response_model=User)
def update_user(user_id: int, payload: UserUpdate):
    user = _db.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    # si cambia email/full_name
    updated = user.model_copy(update=payload.model_dump(exclude_unset=True))
    _db[user_id] = updated
    return updated

@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int):
    if user_id not in _db:
        raise HTTPException(status_code=404, detail="user not found")
    del _db[user_id]
    return

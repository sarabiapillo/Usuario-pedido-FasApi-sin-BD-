from fastapi import APIRouter, HTTPException, Depends
from typing import List
from application.services.user_service import UserService
from core.domain.entities import User
from infrastructure.api.v1.schemas import (
    UserCreateRequest, 
    UserUpdateRequest, 
    UserResponse
)

router = APIRouter(prefix="/users", tags=["Usuarios"])

# Repositorio en memoria
class InMemoryUserRepository:
    def __init__(self):
        self.users = {}
        self._init_sample_data()
    
    def _init_sample_data(self):
        sample = [
            User("user_1", "Ana Lopez", "ana@email.com", 25),
            User("user_2", "Pedro Ruiz", "pedro@email.com", 30),
            User("user_3", "Maria Garcia", "maria@email.com", 28)
        ]
        for user in sample:
            self.users[user.id] = user
    
    def save(self, user: User) -> User:
        self.users[user.id] = user
        return user
    
    def find_by_id(self, user_id: str):
        return self.users.get(user_id)
    
    def find_all(self):
        return list(self.users.values())
    
    def update(self, user: User) -> User:
        if user.id in self.users:
            self.users[user.id] = user
            return user
        return None
    
    def delete(self, user_id: str) -> bool:
        if user_id in self.users:
            del self.users[user_id]
            return True
        return False
    
    def find_by_email(self, email: str):
        for user in self.users.values():
            if user.email == email:
                return user
        return None

def get_user_service():
    repo = InMemoryUserRepository()
    return UserService(repo)

@router.post("/", response_model=UserResponse, status_code=201)
def create_user(
    request: UserCreateRequest,
    service: UserService = Depends(get_user_service)
):
    try:
        user = service.create_user(
            name=request.name,
            email=request.email,
            age=request.age
        )
        return UserResponse(**user.to_dict())
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[UserResponse])
def get_all_users(service: UserService = Depends(get_user_service)):
    users = service.get_all_users()
    return [UserResponse(**user.to_dict()) for user in users]

@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: str, 
             service: UserService = Depends(get_user_service)):
    try:
        user = service.get_user(user_id)
        return UserResponse(**user.to_dict())
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: str,
    request: UserUpdateRequest,
    service: UserService = Depends(get_user_service)
):
    try:
        user = service.update_user(
            user_id=user_id,
            name=request.name,
            email=request.email,
            age=request.age
        )
        return UserResponse(**user.to_dict())
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{user_id}")
def delete_user(user_id: str, 
                service: UserService = Depends(get_user_service)):
    try:
        success = service.delete_user(user_id)
        return {"message": f"Usuario {user_id} eliminado", 
                "success": success}
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))
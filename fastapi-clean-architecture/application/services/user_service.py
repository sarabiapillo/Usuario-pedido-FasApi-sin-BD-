import time
from typing import List
from core.domain.entities import User
from core.domain.exceptions import (
    ValidationException, 
    NotFoundException, 
    BusinessException
)
from application.ports.repositories import UserRepositoryPort

class UserService:
    """Servicio de aplicacion para usuarios"""
    
    def __init__(self, repository: UserRepositoryPort):
        self.repository = repository
    
    def create_user(self, name: str, email: str, age: int) -> User:
        # Validaciones
        if not name or len(name.strip()) < 2:
            raise ValidationException(
                "El nombre debe tener al menos 2 caracteres")
        
        if "@" not in email or "." not in email:
            raise ValidationException("Email invalido")
        
        if age < 0 or age > 120:
            raise ValidationException(
                "La edad debe estar entre 0 y 120 años")
        
        # Verificar email unico
        existing = self.repository.find_by_email(email.lower())
        if existing:
            raise BusinessException(
                f"El email {email} ya esta registrado")
        
        # Crear usuario
        user_id = f"user_{int(time.time() * 1000)}"
        user = User(
            user_id=user_id,
            name=name.strip(),
            email=email.lower(),
            age=age
        )
        
        return self.repository.save(user)
    
    def get_user(self, user_id: str) -> User:
        user = self.repository.find_by_id(user_id)
        if not user:
            raise NotFoundException(
                f"Usuario con ID {user_id} no encontrado")
        return user
    
    def get_all_users(self) -> List[User]:
        return self.repository.find_all()
    
    def update_user(self, user_id: str, name: str = None, 
                   email: str = None, age: int = None) -> User:
        user = self.get_user(user_id)
        
        if name:
            if len(name.strip()) < 2:
                raise ValidationException(
                    "El nombre debe tener al menos 2 caracteres")
            user.name = name.strip()
        
        if email:
            if "@" not in email or "." not in email:
                raise ValidationException("Email invalido")
            
            existing = self.repository.find_by_email(email.lower())
            if existing and existing.id != user_id:
                raise BusinessException(
                    f"El email {email} ya esta registrado")
            
            user.email = email.lower()
        
        if age is not None:
            if age < 0 or age > 120:
                raise ValidationException(
                    "La edad debe estar entre 0 y 120 años")
            user.age = age
        
        return self.repository.update(user)
    
    def delete_user(self, user_id: str) -> bool:
        self.get_user(user_id)  # Verificar que existe
        return self.repository.delete(user_id)
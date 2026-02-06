from abc import ABC, abstractmethod
from typing import List, Optional
from core.domain.entities import User, Product

class UserRepositoryPort(ABC):
    @abstractmethod
    def save(self, user: User) -> User:
        pass
    
    @abstractmethod
    def find_by_id(self, user_id: str) -> Optional[User]:
        pass
    
    @abstractmethod
    def find_all(self) -> List[User]:
        pass
    
    @abstractmethod
    def update(self, user: User) -> User:
        pass
    
    @abstractmethod
    def delete(self, user_id: str) -> bool:
        pass
    
    @abstractmethod
    def find_by_email(self, email: str) -> Optional[User]:
        pass

class ProductRepositoryPort(ABC):
    @abstractmethod
    def save(self, product: Product) -> Product:
        pass
    
    @abstractmethod
    def find_by_id(self, product_id: str) -> Optional[Product]:
        pass
    
    @abstractmethod
    def find_all(self) -> List[Product]:
        pass
    
    @abstractmethod
    def update(self, product: Product) -> Product:
        pass
    
    @abstractmethod
    def delete(self, product_id: str) -> bool:
        pass
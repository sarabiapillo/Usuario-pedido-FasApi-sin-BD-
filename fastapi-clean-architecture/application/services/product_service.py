import time
from typing import List
from core.domain.entities import Product
from core.domain.exceptions import (
    ValidationException, 
    NotFoundException, 
    BusinessException
)
from application.ports.repositories import ProductRepositoryPort

class ProductService:
    """Servicio de aplicacion para productos/pedidos"""
    
    def __init__(self, repository: ProductRepositoryPort):
        self.repository = repository
    
    def create_product(self, name: str, price: float, quantity: int) -> Product:
        # Validaciones
        if not name or len(name.strip()) < 2:
            raise ValidationException(
                "El nombre debe tener al menos 2 caracteres")
        
        if price <= 0:
            raise ValidationException(
                "El precio debe ser mayor a 0")
        
        if quantity <= 0:
            raise ValidationException(
                "La cantidad debe ser mayor a 0")
        
        # Crear producto/pedido
        product_id = f"product_{int(time.time() * 1000)}"
        product = Product(
            product_id=product_id,
            name=name.strip(),
            price=price,
            quantity=quantity
        )
        
        return self.repository.save(product)
    
    def get_product(self, product_id: str) -> Product:
        product = self.repository.find_by_id(product_id)
        if not product:
            raise NotFoundException(
                f"Producto con ID {product_id} no encontrado")
        return product
    
    def get_all_products(self) -> List[Product]:
        return self.repository.find_all()
    
    def update_product(self, product_id: str, name: str = None, 
                      price: float = None, quantity: int = None) -> Product:
        product = self.get_product(product_id)
        
        if name:
            if len(name.strip()) < 2:
                raise ValidationException(
                    "El nombre debe tener al menos 2 caracteres")
            product.name = name.strip()
        
        if price is not None:
            if price <= 0:
                raise ValidationException(
                    "El precio debe ser mayor a 0")
            product.price = price
        
        if quantity is not None:
            if quantity <= 0:
                raise ValidationException(
                    "La cantidad debe ser mayor a 0")
            product.quantity = quantity
        
        # Recalcular total
        product.total = product.price * product.quantity
        
        return self.repository.update(product)
    
    def delete_product(self, product_id: str) -> bool:
        self.get_product(product_id)  # Verificar que existe
        return self.repository.delete(product_id)

from fastapi import APIRouter, HTTPException, Depends
from typing import List
from application.services.product_service import ProductService
from core.domain.entities import Product
from infrastructure.api.v1.schemas import (
    ProductCreateRequest, 
    ProductUpdateRequest, 
    ProductResponse
)

router = APIRouter(prefix="/products", tags=["Pedidos/Productos"])

# Repositorio en memoria
class InMemoryProductRepository:
    def __init__(self):
        self.products = {}
        self._init_sample_data()
    
    def _init_sample_data(self):
        sample = [
            Product("product_1", "Laptop Gamer", 1500.00, 2),
            Product("product_2", "Mouse Inalambrico", 25.50, 5),
            Product("product_3", "Teclado Mecanico", 89.99, 3)
        ]
        for product in sample:
            self.products[product.id] = product
    
    def save(self, product: Product) -> Product:
        self.products[product.id] = product
        return product
    
    def find_by_id(self, product_id: str):
        return self.products.get(product_id)
    
    def find_all(self):
        return list(self.products.values())
    
    def update(self, product: Product) -> Product:
        if product.id in self.products:
            self.products[product.id] = product
            return product
        return None
    
    def delete(self, product_id: str) -> bool:
        if product_id in self.products:
            del self.products[product_id]
            return True
        return False

def get_product_service():
    repo = InMemoryProductRepository()
    return ProductService(repo)

@router.post("/", response_model=ProductResponse, status_code=201)
def create_product(
    request: ProductCreateRequest,
    service: ProductService = Depends(get_product_service)
):
    """Crear un nuevo pedido/producto"""
    try:
        product = service.create_product(
            name=request.name,
            price=request.price,
            quantity=request.quantity
        )
        return ProductResponse(**product.to_dict())
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[ProductResponse])
def get_all_products(service: ProductService = Depends(get_product_service)):
    """Listar todos los pedidos/productos"""
    products = service.get_all_products()
    return [ProductResponse(**product.to_dict()) for product in products]

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(
    product_id: str, 
    service: ProductService = Depends(get_product_service)
):
    """Consultar información de un pedido/producto"""
    try:
        product = service.get_product(product_id)
        return ProductResponse(**product.to_dict())
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: str,
    request: ProductUpdateRequest,
    service: ProductService = Depends(get_product_service)
):
    """Modificar un pedido/producto existente"""
    try:
        product = service.update_product(
            product_id=product_id,
            name=request.name,
            price=request.price,
            quantity=request.quantity
        )
        return ProductResponse(**product.to_dict())
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{product_id}")
def delete_product(
    product_id: str, 
    service: ProductService = Depends(get_product_service)
):
    """Eliminar un pedido/producto"""
    try:
        success = service.delete_product(product_id)
        return {
            "message": f"Producto {product_id} eliminado", 
            "success": success
        }
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

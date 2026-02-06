class User:
    """Entidad Usuario para microservicio 8001"""
    
    def __init__(self, user_id: str = None, name: str = "", 
                 email: str = "", age: int = 0):
        self.id = user_id
        self.name = name
        self.email = email
        self.age = age
    
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "age": self.age
        }
    
    def update_info(self, name: str = None, 
                    email: str = None, age: int = None):
        if name:
            self.name = name
        if email:
            self.email = email
        if age is not None:
            self.age = age

class Product:
    """Entidad Producto/Pedido para microservicio 8002"""
    
    def __init__(self, product_id: str = None, name: str = "", 
                 price: float = 0.0, quantity: int = 1):
        self.id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity
        self.total = price * quantity
    
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "price": self.price,
            "quantity": self.quantity,
            "total": self.total
        }
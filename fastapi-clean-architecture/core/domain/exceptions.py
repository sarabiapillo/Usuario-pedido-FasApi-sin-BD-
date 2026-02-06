class DomainException(Exception):
    """Excepcion base del dominio"""
    pass

class ValidationException(DomainException):
    """Error de validacion"""
    pass

class NotFoundException(DomainException):
    """Recurso no encontrado"""
    pass

class BusinessException(DomainException):
    """Error de regla de negocio"""
    pass
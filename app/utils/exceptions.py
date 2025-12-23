"""
Custom exceptions for the restaurant application
"""


class AppException(Exception):
    """Base exception for all application errors"""
    def __init__(self, message: str, code: str = "APP_ERROR"):
        self.message = message
        self.code = code
        super().__init__(self.message)


class DatabaseException(AppException):
    """Exception raised for database-related errors"""
    def __init__(self, message: str):
        super().__init__(message, code="DB_ERROR")


class OrderNotFoundException(AppException):
    """Exception raised when an order is not found"""
    def __init__(self, order_id: int):
        message = f"Order with ID {order_id} not found"
        super().__init__(message, code="ORDER_NOT_FOUND")
        self.order_id = order_id


class MenuItemNotFoundException(AppException):
    """Exception raised when a menu item is not found"""
    def __init__(self, item_id: str):
        message = f"Menu item with ID '{item_id}' not found"
        super().__init__(message, code="MENU_ITEM_NOT_FOUND")
        self.item_id = item_id


class ValidationException(AppException):
    """Exception raised for validation errors"""
    def __init__(self, message: str, field: str = None):
        super().__init__(message, code="VALIDATION_ERROR")
        self.field = field


class ChatbotException(AppException):
    """Exception raised for chatbot-related errors"""
    def __init__(self, message: str):
        super().__init__(message, code="CHATBOT_ERROR")


class ConfigurationException(AppException):
    """Exception raised for configuration errors"""
    def __init__(self, message: str):
        super().__init__(message, code="CONFIG_ERROR")

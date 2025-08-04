class APIError(Exception):
    """Базовое исключение для ошибок API"""
    pass

class InvalidResponseError(Exception):
    """Исключение при невалидном ответе от API"""
    pass
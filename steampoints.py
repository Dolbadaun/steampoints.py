"""
steampoints.py - Плагин для управления очками (поинтами)

При покупке очков количество автоматически округляется вниз 
до ближайшего числа, кратного 100.
Например: 1042 → 1000, 250 → 200, 99 → 0
"""


def round_down_to_hundred(amount: int) -> int:
    """
    Округляет количество очков вниз до ближайшего числа, кратного 100.
    
    Args:
        amount: Исходное количество очков
        
    Returns:
        Количество очков, округлённое вниз до кратного 100
        
    Examples:
        >>> round_down_to_hundred(1042)
        1000
        >>> round_down_to_hundred(250)
        200
        >>> round_down_to_hundred(99)
        0
        >>> round_down_to_hundred(100)
        100
    """
    if amount < 0:
        raise ValueError("Количество очков не может быть отрицательным")
    return (amount // 100) * 100


class GlassesPurchase:
    """Класс для обработки покупки очков (glasses/points)."""
    
    def __init__(self):
        self.pending_orders = []
    
    def create_order(self, requested_amount: int) -> dict:
        """
        Создаёт заказ на покупку очков.
        Количество автоматически округляется вниз до кратного 100.
        
        Args:
            requested_amount: Запрошенное количество очков
            
        Returns:
            Словарь с информацией о заказе
        """
        if requested_amount < 0:
            raise ValueError("Количество очков не может быть отрицательным")
        
        # Округляем вниз до кратного 100
        actual_amount = round_down_to_hundred(requested_amount)
        
        order = {
            "requested_amount": requested_amount,
            "actual_amount": actual_amount,
            "rounded_off": requested_amount - actual_amount,
            "status": "pending"
        }
        
        self.pending_orders.append(order)
        
        return order
    
    def process_purchase(self, requested_amount: int) -> int:
        """
        Обрабатывает покупку очков и возвращает количество к выдаче.
        
        Args:
            requested_amount: Запрошенное количество очков
            
        Returns:
            Количество очков к выдаче (округлённое вниз до кратного 100)
        """
        order = self.create_order(requested_amount)
        return order["actual_amount"]


# Глобальный экземпляр для удобного использования
_purchase_handler = GlassesPurchase()


def purchase_glasses(amount: int) -> int:
    """
    Основная функция для покупки очков.
    Автоматически округляет количество вниз до кратного 100.
    
    Args:
        amount: Запрошенное количество очков
        
    Returns:
        Количество очков к выдаче
        
    Examples:
        >>> purchase_glasses(1042)
        1000
        >>> purchase_glasses(550)
        500
        >>> purchase_glasses(100)
        100
    """
    return _purchase_handler.process_purchase(amount)


if __name__ == "__main__":
    # Демонстрация работы
    test_amounts = [1042, 250, 99, 100, 500, 1999, 0]
    
    print("Демонстрация округления при покупке очков:")
    print("-" * 45)
    
    for amount in test_amounts:
        result = purchase_glasses(amount)
        print(f"Запрошено: {amount:5d} → К выдаче: {result:5d}")

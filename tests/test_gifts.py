from app.services import calculate_summary


def test_calculate_summary_basic():
    gifts = [
        {"recipient": "Мама", "gift": "Книга", "category": "Книги", "price": 500.0},
        {"recipient": "Тато", "gift": "Термос", "category": "Дім", "price": 1500.0},
    ]
    result = calculate_summary(gifts)
    assert result["count"] == 2
    assert result["total_cost"] == 2000.0
    assert result["average_price"] == 1000.0
    assert result["most_expensive"]["gift"] == "Термос"


def test_calculate_summary_empty():
    assert calculate_summary([]) == {}


def test_calculate_summary_single_item():
    gifts = [
        {"recipient": "Сестра", "gift": "Свічка", "category": "Дім", "price": 350.0},
    ]
    result = calculate_summary(gifts)
    assert result["count"] == 1
    assert result["total_cost"] == 350.0
    assert result["average_price"] == 350.0
    assert result["most_expensive"]["recipient"] == "Сестра"
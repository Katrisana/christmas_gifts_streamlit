def calculate_summary(gifts: list[dict]) -> dict:
	"""Обчислює загальну вартість, середню ціну та знаходить найдорожчий подарунок."""
	if not gifts:
		return {}

	total_cost = sum(item["price"] for item in gifts)
	count = len(gifts)

	try:
		average_price = total_cost / count
	except ZeroDivisionError:
		average_price = 0.0

	most_expensive = max(gifts, key=lambda item: item["price"])

	return {
		"count": count,
		"total_cost": total_cost,
		"average_price": average_price,
		"most_expensive": most_expensive,
	}

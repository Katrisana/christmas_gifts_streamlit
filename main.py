from app.config import DATA_FILE
from app.data_loader import load_gifts
from app.services import calculate_summary


def main() -> None:
	print("=== Аналіз різдвяних подарунків ===")
	gifts = load_gifts(DATA_FILE)

	if not gifts:
		print("Немає валідних даних для аналізу. Роботу завершено.")
		return

	summary = calculate_summary(gifts)

	print("\n--- Підсумковий звіт ---")
	print(f"Успішно оброблено подарунків: {summary['count']}")
	print(f"Загальний бюджет: {summary['total_cost']:.2f} грн")
	print(f"Середня вартість подарунка: {summary['average_price']:.2f} грн")

	top_gift = summary["most_expensive"]
	print(
		f"Найдорожчий подарунок: «{top_gift['gift']}» для {top_gift['recipient']} "
		f"({top_gift['price']:.2f} грн)"
	)


if __name__ == "__main__":
	main()

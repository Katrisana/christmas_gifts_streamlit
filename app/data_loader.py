import csv
from pathlib import Path
from app.exceptions import InvalidGiftDataError


def load_gifts(filepath: Path) -> list[dict]:
    """Зчитує список подарунків із CSV-файлу, пропускаючи рядки з помилками."""
    valid_gifts = []

    try:
        with filepath.open(mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for line_num, row in enumerate(reader, start=2):
                try:
                    recipient = (row.get("recipient") or "").strip()
                    gift = (row.get("gift") or "").strip()
                    category = (row.get("category") or "").strip()

                    if not recipient or not gift:
                        raise InvalidGiftDataError("порожнє ім'я отримувача або назва подарунка")

                    # Якщо в рядку не вистачало коми (як у 10-му рядку), price_uah буде None
                    raw_price = row["price_uah"]
                    if raw_price is None:
                        raise InvalidGiftDataError("відсутня колонка з ціною (порушено структуру рядка)")

                    price = float(raw_price)

                    if price <= 0:
                        raise InvalidGiftDataError(f"ціна має бути більшою за 0 (отримано {price})")

                    valid_gifts.append({
                        "recipient": recipient,
                        "gift": gift,
                        "category": category,
                        "price": price,
                    })

                except KeyError as e:
                    print(f"[Попередження, рядок {line_num}]: відсутня очікувана колонка {e}. Рядок пропущено.")
                except ValueError:
                    print(f"[Попередження, рядок {line_num}]: некоректне числове значення ціни '{row.get('price_uah')}'. Рядок пропущено.")
                except InvalidGiftDataError as e:
                    print(f"[Попередження, рядок {line_num}]: {e}. Рядок пропущено.")

    except FileNotFoundError:
        print(f"[Помилка]: файл даних не знайдено за шляхом:\n  {filepath}")
        print("Перевірте наявність файлу в папці data/ та спробуйте ще раз.")
        return []

    return valid_gifts

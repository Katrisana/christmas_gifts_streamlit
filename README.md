# Аналіз бюджету різдвяних подарунків

Вебзастосунок для планування святкового бюджету, який допомагає дізнатися, скільки грошей іде на подарунки в різних категоріях, які позиції найдорожчі, а також додавати власні варіанти подарунків. Створено на базі консольної програми з домашнього завдання 5.

## Онлайн-версія
https://christmasgiftsapp-neflyh2qsiayhc3qvoq9fz.streamlit.app/

## Структура проєкту
- `streamlit_app.py` — вебсторінка на Streamlit (фільтри, форма додавання, показники, таблиця, графік).
- `main.py` — консольна версія з домашнього завдання 5.
- `app/` — спільна логіка (`config.py`, `data_loader.py`, `services.py`, `exceptions.py`).
- `data/gifts.csv` — вигаданий набір даних для демонстрації.
- `tests/test_gifts.py` — автотести для логіки розрахунків (`test_output.txt` — вивід тестів).
- `screen_main.png`, `screen_error.png` — скриншоти головного екрану та повідомлення про помилку.

## Як запустити локально

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run streamlit_app.py
```

Запуск тестів:
```bash
python -m pytest -v
```
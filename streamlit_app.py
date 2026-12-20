import pandas as pd
import streamlit as st

from app.config import DATA_FILE
from app.data_loader import load_gifts
from app.exceptions import InvalidGiftDataError
from app.services import calculate_summary

st.set_page_config(page_title="Різдвяні подарунки", layout="wide")

st.title("Аналіз бюджету різдвяних подарунків")
st.info(
    "Оберіть категорії або максимальну ціну в бічній панелі ліворуч, "
    "або додайте власний подарунок (із новою категорією чи отримувачем)."
)

# 1. Завантаження даних через логіку з пакета app/ у пам'ять сесії (st.session_state)
if "gifts" not in st.session_state:
    try:
        if not DATA_FILE.exists():
            raise FileNotFoundError(f"Файл даних не знайдено: {DATA_FILE}")

        loaded = load_gifts(DATA_FILE)

        if not loaded:
            raise InvalidGiftDataError("У файлі немає жодного коректного запису про подарунок.")

        st.session_state.gifts = loaded

    except (FileNotFoundError, InvalidGiftDataError) as e:
        st.error(f"Помилка завантаження даних: {e}")
        st.stop()
    except Exception as e:
        st.error(f"Неочікувана помилка: {e}")
        st.stop()

gifts = st.session_state.gifts
df = pd.DataFrame(gifts)

# 2. Фільтри в бічній панелі
st.sidebar.header("Фільтри")

all_categories = sorted(df["category"].unique().tolist())
selected_categories = st.sidebar.multiselect(
    "Категорія подарунка",
    options=all_categories,
    default=all_categories,
)

max_possible_price = int(df["price"].max())
max_price = st.sidebar.slider(
    "Максимальна ціна, грн",
    min_value=0,
    max_value=max_possible_price,
    value=max_possible_price,
    step=50,
)

# 3. Форма для додавання нового подарунка, категорії чи отримувача
st.sidebar.divider()
with st.sidebar.expander("➕ Додати подарунок / категорію"):
    with st.form("add_gift_form", clear_on_submit=True):
        new_recipient = st.text_input("Кому даруємо (можна нове ім'я)")
        new_gift = st.text_input("Назва подарунка")
        new_category = st.text_input("Категорія (можна нову)")
        new_price = st.number_input("Ціна, грн", min_value=1.0, value=500.0, step=50.0)
        submitted = st.form_submit_button("Додати")

        if submitted:
            if not new_recipient.strip() or not new_gift.strip() or not new_category.strip():
                st.error("Заповніть усі поля!")
            else:
                st.session_state.gifts.append({
                    "recipient": new_recipient.strip(),
                    "gift": new_gift.strip(),
                    "category": new_category.strip(),
                    "price": float(new_price),
                })
                st.success("Додано!")
                st.rerun()

# Застосування фільтрів
filtered_gifts = [
    g for g in gifts
    if g["category"] in selected_categories and g["price"] <= max_price
]

# 4. Обробка порожнього результату фільтра
if not filtered_gifts:
    st.warning("За вибраними фільтрами подарунків не знайдено. Спробуйте змінити категорію або збільшити ціну.")
    st.stop()

# 5. Розрахунки через app/services.py (логіку не переписуємо!)
summary = calculate_summary(filtered_gifts)
filtered_df = pd.DataFrame(filtered_gifts)

# 6. Показники (metrics)
col1, col2, col3, col4 = st.columns(4)
col1.metric("Кількість подарунків", summary["count"])
col2.metric("Загальний бюджет, грн", f"{summary['total_cost']:.2f}")
col3.metric("Середня ціна, грн", f"{summary['average_price']:.2f}")

top_gift = summary["most_expensive"]
col4.metric(
    "Найдорожчий подарунок",
    f"{top_gift['price']:.2f} грн",
    help=f"«{top_gift['gift']}» для {top_gift['recipient']}",
)

st.divider()

# 7. Таблиця та графік у вкладках
tab_table, tab_chart = st.tabs(["Таблиця подарунків", "Графік витрат"])

with tab_table:
    st.subheader("Список подарунків")
    display_df = filtered_df.rename(columns={
        "recipient": "Отримувач",
        "gift": "Подарунок",
        "category": "Категорія",
        "price": "Ціна, грн",
    })
    st.dataframe(display_df, use_container_width=True, hide_index=True)

    # Кнопка завантаження оновленого CSV
    csv_bytes = df.rename(columns={"price": "price_uah"}).to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Завантажити оновлений список (CSV)",
        data=csv_bytes,
        file_name="gifts_updated.csv",
        mime="text/csv",
    )

with tab_chart:
    st.subheader("Витрати за категоріями, грн")
    chart_data = (
        filtered_df.groupby("category", as_index=False)["price"]
        .sum()
        .rename(columns={"category": "Категорія", "price": "Сума, грн"})
    )
    st.bar_chart(chart_data, x="Категорія", y="Сума, грн")
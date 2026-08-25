import streamlit as st

st.title("💰 Инвестиционный калькулятор")

st.header("Параметры")

initial_amount = st.number_input(
    "Начальная сумма, ₸",
    min_value=0,
    value=1_000_000,
    step=10_000
)

monthly_payment = st.number_input(
    "Ежемесячное пополнение, ₸",
    min_value=0,
    value=50_000,
    step=5_000
)

annual_rate = st.number_input(
    "Годовая доходность, %",
    min_value=0.0,
    value=15.0,
    step=0.1
)

years = st.number_input(
    "Срок, лет",
    min_value=1,
    max_value=50,
    value=10,
    step=1
)

if st.button("Рассчитать", type="primary"):

    monthly_rate = annual_rate / 100 / 12
    months = years * 12

    final_amount = initial_amount

    for month in range(months):
        final_amount = final_amount * (1 + monthly_rate)
        final_amount += monthly_payment

    total_invested = initial_amount + monthly_payment * months
    profit = final_amount - total_invested

    st.divider()

    st.header("Результат")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Итоговая сумма",
            f"{final_amount:,.0f} ₸"
        )

    with col2:
        st.metric(
            "Вложено",
            f"{total_invested:,.0f} ₸"
        )

    with col3:
        st.metric(
            "Доход",
            f"{profit:,.0f} ₸"
        )
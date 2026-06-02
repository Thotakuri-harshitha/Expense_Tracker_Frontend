import streamlit as st
import requests
import pandas as pd


# PAGE CONFIG

st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)


# CUSTOM CSS

st.markdown("""
<style>
h1 {
    text-align:center;
    color:#2E86C1;
}
.stButton>button {
    width:100%;
    border-radius:10px;
}
</style>
""", unsafe_allow_html=True)


# BACKEND URL

BASE_URL = "https://expense-tracker-be-2-rtuj.onrender.com"


# TITLE

st.title("💰 Smart Expense Tracker Dashboard")
st.caption("📊 Manage Your Expenses Efficiently")


# SIDEBAR

menu = st.sidebar.selectbox(
    "📌 Menu",
    [
        "🏠 Home",
        "➕ Add Expense",
        "📋 View Expenses",
        "✏️ Update Expense",
        "🗑️ Delete Expense",
        "🔍 Search Expense",
        "📊 Sort Expenses"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 👩‍💻 Developer")
st.sidebar.write("Harshitha")
st.sidebar.write("Python | FastAPI | MySQL | Streamlit")

# HOME PAGE

if menu == "🏠 Home":

    st.markdown("""
    ## 👋 Welcome to Smart Expense Tracker

    Track your daily expenses and manage your finances easily.

    ### ✨ Features

    ✅ Add Expenses

    ✅ View Expenses

    ✅ Update Expenses

    ✅ Delete Expenses

    ✅ Search by Category

    ✅ Sort Expenses

    ---
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("💰 Expense Tracking", "Easy")

    with col2:
        st.metric("📂 Categories", "6")

    with col3:
        st.metric("⚡ Backend", "FastAPI")

    st.markdown("---")

    st.success("🚀 Built using Streamlit + FastAPI + MySQL + Render")

# ADD EXPENSE

elif menu == "➕ Add Expense":

    st.header("➕ Add Expense")

    title = st.text_input("Expense Title")
    amount = st.number_input("Amount", min_value=0.0)

    category = st.selectbox(
        "Category",
        ["Food", "Medicines", "Travel", "Shopping", "Bills", "Fuel"]
    )

    if st.button("Add Expense"):

        payload = {
            "title": title,
            "amount": amount,
            "category": category,
            "description": "",
            "payment_method": "Cash"
        }

        res = requests.post(f"{BASE_URL}/expenses", json=payload)

        if res.status_code == 200:
            st.success("✅ Expense Added Successfully")
        else:
            st.error(res.text)

# VIEW EXPENSES

elif menu == "📋 View Expenses":

    st.header("📋 All Expenses")

    res = requests.get(f"{BASE_URL}/expenses")

    if res.status_code == 200:
        data = res.json().get("expenses", [])
        st.dataframe(pd.DataFrame(data), use_container_width=True)
    else:
        st.error(res.text)

# UPDATE EXPENSE

elif menu == "✏️ Update Expense":

    st.header("✏️ Update Expense")

    expense_id = st.number_input("Expense ID", min_value=1)

    title = st.text_input("New Title")
    amount = st.number_input("New Amount", min_value=0.0)

    category = st.selectbox(
        "New Category",
        ["Food", "Medicines", "Travel", "Shopping", "Bills", "Fuel"]
    )

    if st.button("Update Expense"):

        payload = {
            "title": title,
            "amount": amount,
            "category": category,
            "description": "",
            "payment_method": "Cash"
        }

        res = requests.put(
            f"{BASE_URL}/expenses/{expense_id}",
            json=payload
        )

        if res.status_code == 200:
            st.success("✅ Expense Updated Successfully")
        else:
            st.error(res.text)


# DELETE EXPENSE

elif menu == "🗑️ Delete Expense":

    st.header("🗑️ Delete Expense")

    expense_id = st.number_input("Expense ID", min_value=1)

    if st.button("Delete Expense"):

        res = requests.delete(
            f"{BASE_URL}/expenses/{expense_id}"
        )

        if res.status_code == 200:
            st.success("✅ Expense Deleted Successfully")
        else:
            st.error(res.text)


# SEARCH EXPENSE

elif menu == "🔍 Search Expense":

    st.header("🔍 Search Expense")

    category = st.selectbox(
        "Category",
        ["Food", "Medicines", "Travel", "Shopping", "Bills", "Fuel"]
    )

    if st.button("Search"):

        res = requests.get(
            f"{BASE_URL}/search?category={category}"
        )

        if res.status_code == 200:
            data = res.json().get("expenses", [])
            st.dataframe(pd.DataFrame(data), use_container_width=True)
        else:
            st.error(res.text)

# SORT EXPENSES

elif menu == "📊 Sort Expenses":

    st.header("📊 Sort Expenses")

    sort_by = st.selectbox(
        "Sort By",
        ["price_desc", "price_asc", "date_desc", "date_asc"]
    )

    res = requests.get(
        f"{BASE_URL}/sort?sort_by={sort_by}"
    )

    if res.status_code == 200:
        data = res.json().get("expenses", [])
        st.dataframe(pd.DataFrame(data), use_container_width=True)
    else:
        st.error(res.text)

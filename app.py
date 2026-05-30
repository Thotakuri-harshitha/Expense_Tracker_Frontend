import streamlit as st
import requests
import pandas as pd

BASE_URL = "https://expense-tracker-backend-1-y0a0.onrender.com"

st.title("💰 Expense Tracker App")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Expense", "View Expenses", "Update Expense", "Delete Expense", "Search Expense", "Sort Expenses"]
)

# -----------------------------------
# ADD EXPENSE
# -----------------------------------
if menu == "Add Expense":

    st.header("Add Expense")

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
            st.success(res.json().get("message", "Added Successfully"))

            r = requests.get(f"{BASE_URL}/expenses")
            if r.status_code == 200:
                data = r.json().get("expenses", [])
                st.dataframe(pd.DataFrame(data))
            else:
                st.error(r.text)
        else:
            st.error(res.text)

# -----------------------------------
# VIEW EXPENSES
# -----------------------------------
elif menu == "View Expenses":

    st.header("All Expenses")

    res = requests.get(f"{BASE_URL}/expenses")

    if res.status_code == 200:
        data = res.json().get("expenses", [])
        st.dataframe(pd.DataFrame(data))
    else:
        st.error(res.text)

# -----------------------------------
# UPDATE EXPENSE
# -----------------------------------
elif menu == "Update Expense":

    st.header("Update Expense")

    expense_id = st.number_input("Expense ID", min_value=1)

    title = st.text_input("New Title")
    amount = st.number_input("New Amount", min_value=0.0)

    category = st.selectbox(
        "New Category",
        ["Food", "Medicines", "Travel", "Shopping", "Bills", "Fuel"]
    )

    if st.button("Update"):

        payload = {
            "title": title,
            "amount": amount,
            "category": category,
            "description": "",
            "payment_method": "Cash"
        }

        res = requests.put(f"{BASE_URL}/expenses/{expense_id}", json=payload)

        if res.status_code == 200:
            st.success(res.json().get("message", "Updated Successfully"))
        else:
            st.error(res.text)

# -----------------------------------
# DELETE EXPENSE
# -----------------------------------
elif menu == "Delete Expense":

    st.header("Delete Expense")

    expense_id = st.number_input("Expense ID", min_value=1)

    if st.button("Delete"):

        res = requests.delete(f"{BASE_URL}/expenses/{expense_id}")

        if res.status_code == 200:
            st.success(res.json().get("message", "Deleted Successfully"))
        else:
            st.error(res.text)

# -----------------------------------
# SEARCH EXPENSE
# -----------------------------------
elif menu == "Search Expense":

    st.header("Search by Category")

    category = st.selectbox(
        "Category",
        ["Food", "Medicines", "Travel", "Shopping", "Bills", "Fuel"]
    )

    if st.button("Search"):

        res = requests.get(f"{BASE_URL}/search?category={category}")

        if res.status_code == 200:
            data = res.json().get("expenses", [])
            st.dataframe(pd.DataFrame(data))
        else:
            st.error(res.text)

# -----------------------------------
# SORT EXPENSES
# -----------------------------------
elif menu == "Sort Expenses":

    st.header("Sort Expenses")

    sort_by = st.selectbox(
        "Sort By",
        ["price_desc", "price_asc", "date_desc", "date_asc"]
    )

    res = requests.get(f"{BASE_URL}/sort?sort_by={sort_by}")

    if res.status_code == 200:
        data = res.json().get("expenses", [])
        st.dataframe(pd.DataFrame(data))
    else:
        st.error(res.text)
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

from auth import register, login
from transactions import add_transaction, delete_transaction
from analytics import get_dataframe
from categorizer import auto_category
from budgets import add_budget, get_budgets

st.set_page_config(
    page_title="Smart Expense Tracker",
    layout="wide"
)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# LOGIN / REGISTER

if not st.session_state.logged_in:

    st.title("💰 Smart Expense Tracker")

    page = st.sidebar.selectbox(
        "Select",
        ["Login", "Register"]
    )

    if page == "Register":

        st.subheader("Register")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Register"):

            try:
                register(username, password)
                st.success("Registration Successful")

            except:
                st.error("User already exists")

    if page == "Login":

        st.subheader("Login")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):

            user = login(username, password)

            if user:
                st.session_state.logged_in = True
                st.rerun()

            else:
                st.error("Invalid Credentials")

# MAIN APP

else:

    st.title("💰 Smart Expense Tracker")

    menu = st.sidebar.selectbox(
        "Menu",
        [
            "Dashboard",
            "Add Expense",
            "Budgets",
            "CSV Import"
        ]
    )

    if st.sidebar.button("Logout"):

        st.session_state.logged_in = False
        st.rerun()

    # ADD EXPENSE

    if menu == "Add Expense":

        st.subheader("Add Expense")

        amount = st.number_input(
            "Amount",
            min_value=0.0
        )

        description = st.text_input(
            "Description"
        )

        expense_date = st.date_input(
            "Date",
            value=date.today()
        )

        if st.button("Save Expense"):

            category = auto_category(description)

            add_transaction(
                "Expense",
                amount,
                category,
                description,
                str(expense_date)
            )

            st.success(
                f"Expense Saved under {category}"
            )

    # BUDGETS

    elif menu == "Budgets":

        st.subheader("Budget Management")

        category = st.selectbox(
            "Category",
            [
                "Food",
                "Travel",
                "Shopping",
                "Bills",
                "Education",
                "Others"
            ]
        )

        budget_amount = st.number_input(
            "Budget Amount",
            min_value=0.0
        )

        if st.button("Save Budget"):

            add_budget(
                category,
                budget_amount
            )

            st.success(
                "Budget Saved"
            )

        st.divider()

        budgets = get_budgets()

        if budgets:

            budget_df = pd.DataFrame(
                budgets,
                columns=[
                    "ID",
                    "Category",
                    "Budget"
                ]
            )

            st.dataframe(
                budget_df,
                use_container_width=True
            )

    # CSV IMPORT

    elif menu == "CSV Import":

        st.subheader("Import CSV")

        uploaded_file = st.file_uploader(
            "Upload CSV",
            type=["csv"]
        )

        if uploaded_file:

            df = pd.read_csv(
                uploaded_file
            )

            st.dataframe(df)

    # DASHBOARD

    elif menu == "Dashboard":

        st.subheader("Dashboard")

        df = get_dataframe()

        if df.empty:

            st.warning(
                "No transactions available"
            )

        else:

            total_expense = df["amount"].sum()

            total_transactions = len(df)

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Total Expense",
                    f"₹{total_expense:,.2f}"
                )

            with col2:

                st.metric(
                    "Transactions",
                    total_transactions
                )

            st.divider()

            st.subheader(
                "Transaction History"
            )

            st.dataframe(
                df,
                use_container_width=True
            )

            st.divider()

            st.subheader(
                "Delete Transaction"
            )

            transaction_id = st.number_input(
                "Enter Transaction ID",
                min_value=1
            )

            if st.button(
                "Delete Transaction"
            ):

                delete_transaction(
                    transaction_id
                )

                st.success(
                    "Transaction Deleted"
                )

                st.rerun()

            st.divider()

            st.subheader(
                "Category Wise Spending"
            )

            pie_chart = px.pie(
                df,
                names="category",
                values="amount"
            )

            st.plotly_chart(
                pie_chart,
                use_container_width=True
            )

            st.divider()

            st.subheader(
                "Expense Trend"
            )

            trend_df = (
                df.groupby("date")["amount"]
                .sum()
                .reset_index()
            )

            line_chart = px.line(
                trend_df,
                x="date",
                y="amount",
                markers=True
            )

            st.plotly_chart(
                line_chart,
                use_container_width=True
            )

            st.divider()

            st.subheader(
                "Budget Alerts"
            )

            budgets = get_budgets()

            for budget in budgets:

                category = budget[1]
                limit_amount = budget[2]

                category_total = df[
                    df["category"] == category
                ]["amount"].sum()

                if category_total > limit_amount:

                    st.error(
                        f"{category} budget exceeded! "
                        f"(₹{category_total:.2f} / ₹{limit_amount:.2f})"
                    )

                else:

                    st.success(
                        f"{category} within budget "
                        f"(₹{category_total:.2f} / ₹{limit_amount:.2f})"
                    )
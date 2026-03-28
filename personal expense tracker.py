import streamlit as st
st.set_page_config(page_title=" Expense Tracker", page_icon="money_with_wings", layout="wide")
st.title("💸Welcome to Your Personal Expense Tracker! ")
if 'expenses' not in st.session_state:
    st.session_state.expenses = []
col1, col2 = st.columns(2)
with col1:
    st.subheader("✙ Add New Expense")
    with st.form("expense form"):
        title = st.text_input("Expense Title")
        amount = st.number_input("Amount", min_value=0.01, step=0.01)
        category = st.selectbox("Category", ["Food", "Travel", "Entertainment", "Shopping", "Groceries", "Other"])
        add=st.form_submit_button("Add Expense")
        if add:
            st.session_state.expenses.append({"title": title, "amount": amount, "category": category})
            st.success("Expense added!")
            st.balloons()
            st.snow()
    with col2:
        st.subheader("📊 Expense Summary")
        st.write(f"Total Expenses: ${sum(expense['amount'] for expense in st.session_state.expenses):.2f}")
        show_details=st.toggle("Show Details")
        if show_details:
            for expense in st.session_state.expenses:
                st.write(f"{expense['title']} - ${expense['amount']:.2f} ({expense['category']})")
        category_summary=st.selectbox("Filter by category",["All", "Food", "Travel", "Entertainment", "Shopping", "Groceries", "Other"])
        if category_summary != "All":
            filtered_expenses = [expense for expense in st.session_state.expenses if expense['category'] == category_summary]
            st.write(f"Total for {category_summary}: ${sum(expense['amount'] for expense in filtered_expenses):.2f}")
        else:
            st.warning("Expense are not added")
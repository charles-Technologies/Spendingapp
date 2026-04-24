import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Create database if it doesn't exist
conn = sqlite3.connect('expenses.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY,
    amount REAL,
    category TEXT,
    description TEXT,
    date TEXT
)''')
c.execute('''CREATE TABLE IF NOT EXISTS budgets (
    category TEXT PRIMARY KEY,
    budget REAL
)''')
conn.commit()

# Function to add expense
def add_expense(amount, category, description, date):
    c.execute("INSERT INTO expenses (amount, category, description, date) VALUES (?, ?, ?, ?)", (amount, category, description, date))
    conn.commit()
    st.success("Expense added successfully!")

# Function to set budget
def set_budget(category, budget):
    c.execute("INSERT OR REPLACE INTO budgets (category, budget) VALUES (?, ?)", (category, budget))
    conn.commit()
    st.success(f"Budget for {category} set to ${budget:.2f}!")

# Streamlit UI
st.title("Personal Finance Tracker")

# Section to set budgets
st.subheader("Set Monthly Budgets")
with st.form("set_budget"):
    budget_category = st.selectbox("Category for Budget", ["Food", "Transport", "Rent", "Other"], key="budget_cat")
    budget_amount = st.number_input("Budget Amount", min_value=0.0, step=0.01, key="budget_amt")
    budget_submitted = st.form_submit_button("Set Budget")
    if budget_submitted:
        set_budget(budget_category, budget_amount)

# Form to add expense
with st.form("add_expense"):
    amount = st.number_input("Amount", min_value=0.0, step=0.01)
    category = st.selectbox("Category", ["Food", "Transport", "Rent", "Other"])
    description = st.text_input("Description")
    date = st.date_input("Date")
    submitted = st.form_submit_button("Add Expense")
    if submitted:
        add_expense(amount, category, description, str(date))

# Display expenses
df = pd.read_sql_query("SELECT * FROM expenses", conn)
st.subheader("Expenses")
st.dataframe(df)

# Total spending
total = df['amount'].sum()
st.subheader(f"Total Spending: ${total:.2f}")

# Get budgets
budgets_df = pd.read_sql_query("SELECT * FROM budgets", conn)
budgets = dict(zip(budgets_df['category'], budgets_df['budget']))

# Budget warnings
st.subheader("Budget Status")
for cat in ["Food", "Transport", "Rent", "Other"]:
    cat_spending = df[df['category'] == cat]['amount'].sum()
    budget = budgets.get(cat, float('inf'))
    if budget == float('inf'):
        st.write(f"{cat}: No budget set. Spent: ${cat_spending:.2f}")
    else:
        percent = (cat_spending / budget) * 100
        if cat_spending > budget:
            st.warning(f"⚠️ You have exceeded your {cat} budget! Spent: ${cat_spending:.2f} / ${budget:.2f}")
        elif percent >= 80:
            st.warning(f"You are nearing your {cat} budget. Spent: ${cat_spending:.2f} / ${budget:.2f} ({percent:.1f}%)")
        else:
            st.write(f"{cat}: Spent: ${cat_spending:.2f} / ${budget:.2f} ({percent:.1f}%)")

# Pie chart
if not df.empty:
    category_sum = df.groupby('category')['amount'].sum()
    fig, ax = plt.subplots()
    ax.pie(category_sum, labels=category_sum.index, autopct='%1.1f%%')
    st.pyplot(fig)

conn.close()
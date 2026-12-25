
from flask import Flask, render_template, request, redirect, url_for
from storage import load_expenses, save_expenses
from datetime import date

app = Flask(__name__)


@app.route("/")
def home():
    expenses = load_expenses()
    total = sum(float(e["amount"]) for e in expenses)

    return render_template(
        "index.html",
        expenses=expenses,
        total=total
    )


@app.route("/add", methods=["POST"])
def add_expense():
    expenses = load_expenses()

    category = request.form.get("category", "").strip().title()
    description = request.form.get("description", "").strip()

    try:
        amount = float(request.form.get("amount", 0))
    except ValueError:
        return "Invalid amount", 400

    if not category or not description or amount <= 0:
        return "Please enter valid expense details", 400

    new_expense = {
        "id": max((e["id"] for e in expenses), default=0) + 1,
        "date": str(date.today()),
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(new_expense)
    save_expenses(expenses)

    return redirect(url_for("home"))


@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete_expense(expense_id):
    expenses = load_expenses()

    expenses = [
        expense for expense in expenses
        if expense["id"] != expense_id
    ]

    save_expenses(expenses)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)


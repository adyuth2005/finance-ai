from flask import Flask, session, render_template, request, redirect
import sqlite3
from utils.ai_model import predict_category 
import matplotlib.pyplot as plt
import os
import datetime
import bcrypt
from flask import jsonify

app = Flask(__name__)
app.secret_key = "your_secret_key"

# Matplotlib Dark Theme Settings
plt.rcParams.update({
    "axes.facecolor": "none",
    "figure.facecolor": "none",
    "text.color": "white",
    "axes.labelcolor": "white",
    "xtick.color": "white",
    "ytick.color": "white",
    "axes.edgecolor": "white"
})

@app.route("/signup", methods = ["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"].strip().lower()
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        existing_user = conn.execute(
            "SELECT * FROM users WHERE LOWER(username)=?", 
            (username,)
        ).fetchone()

        if existing_user:
            conn.close()
            return "Username already exists. Please choose a different username or login."

        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

        conn.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)", 
            (username, hashed_password)
        )
        conn.commit()
        conn.close()

        return redirect("/login")
    
    return render_template("signup.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"].strip().lower()
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        user = conn.execute(
            "SELECT * FROM users WHERE LOWER(username)=LOWER(?)",
            (username,)
        ).fetchone()
        conn.close()

        if user:
            stored_password = user[2]

            # ✅ Simplified bcrypt check
            if bcrypt.checkpw(password.encode('utf-8'), stored_password.encode('utf-8')):
                session["user"] = username
                return redirect("/")
            else:
                return "Invalid credentials"
        else:
            return "User not found"

    return render_template("login.html")
    

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")


@app.route('/')
def home():
    if "user" not in session:
        return redirect("/login")
    
    username = session["user"]

    conn = sqlite3.connect("database.db")

    # Table data
    data = conn.execute(
        "SELECT * FROM transactions WHERE username = ?", 
        (username,)
    ).fetchall()

    # Category data (for pie + insights)
    cat_data = conn.execute(
        "SELECT category, amount FROM transactions WHERE username = ?", 
        (username,)
    ).fetchall()

    # Date data (for line chart)
    date_data = conn.execute(
        "SELECT date, amount FROM transactions WHERE username = ?", 
        (username,)
    ).fetchall()

    conn.close()

    # ================= PIE CHART =================
    categories = {}
    total = 0

    for row in cat_data:
        cat = row[0]
        amt = row[1]

        total += amt
        categories[cat] = categories.get(cat, 0) + amt

    labels = list(categories.keys())
    values = list(categories.values())

    if not os.path.exists("static"):
        os.makedirs("static")

    plt.figure()
    if values:
        plt.pie(values, labels=labels, autopct="%1.1f%%")
    plt.savefig("static/pie_chart.png", transparent=True)
    plt.close()

    # ================= LINE CHART & MONTHLY =================
    monthly = {}
    current_month_key = datetime.datetime.now().strftime("%Y-%m")

    for row in date_data:
        date_str = row[0]
        amount = row[1]

        date_obj = datetime.datetime.strptime(date_str, "%Y-%m-%d")
        month = date_obj.strftime("%Y-%m")

        monthly[month] = monthly.get(month, 0) + amount

    months = sorted(monthly.keys())
    values = [monthly[m] for m in months]

    current_month_total = monthly.get(current_month_key, 0)
    monthly_list = [{"month": m, "total": monthly[m]} for m in reversed(months)]

    plt.figure()
    if values:
        plt.plot(months, values, marker="o")
    plt.title("Monthly Spending Trend")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.xticks(rotation=45)

    plt.savefig("static/line_chart.png", transparent=True)
    plt.close()

    # ================= INSIGHTS =================
    insights = []

    if categories:
        max_category = max(categories, key=categories.get)

        insights.append(f"Total spending: ₹{total}")
        insights.append(f"Highest spending category: {max_category}")

        if categories[max_category] > total * 0.5:
            insights.append(f"Warning: You are spending too much on {max_category}")
    else:
        insights.append("No data available")

    return render_template(
        "index.html",
        data=data,
        insights=insights,
        monthly_list=monthly_list,
        current_month_total=current_month_total
    )


@app.route("/add", methods = ["POST"])
def add():
    username = session.get("user")
    if not username:
        return redirect("/login")

    date = request.form["date"]
    desc = request.form["desc"]
    amount = float(request.form["amount"])
    category = predict_category(desc)

    conn = sqlite3.connect("database.db")
    conn.execute(
        "INSERT INTO transactions (date, description, amount, category, username) VALUES (?, ?, ?, ?, ?)",
        (date, desc, amount, category, username)
    )
    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/dashboard")
def dashboard():
    username = session.get("user")
    if not username:
        return redirect("/login")

    conn = sqlite3.connect("database.db")
    data = conn.execute(
        "SELECT category, amount FROM transactions WHERE username = ?", 
        (username,)
    ).fetchall()
    conn.close()

    categories = {}
    total = 0

    for row in data:
        cat = row[0]
        amt = row[1]

        total += amt
        categories[cat] = categories.get(cat, 0) + amt

    labels = list(categories.keys())
    values = list(categories.values())

    plt.figure()
    plt.pie(values, labels = labels, autopct = "%1.1f%%")

    if not os.path.exists("static"):
        os.makedirs("static")
    
    plt.savefig("static/pie_chart.png", transparent=True)
    plt.close()

    conn = sqlite3.connect("database.db")
    data = conn.execute(
        "SELECT date, amount FROM transactions WHERE username = ?", 
        (username,)
    ).fetchall()
    conn.close()

    monthly = {}

    for row in data:
        date_str = row[0]
        amount = row[1]

        date_obj = datetime.datetime.strptime(date_str, "%Y-%m-%d")
        month = date_obj.strftime("%Y-%m")

        monthly[month] = monthly.get(month, 0) + amount

    months = list(monthly.keys())
    values = list(monthly.values())

    plt.figure()
    plt.plot(months, values, marker = "o")
    plt.title("Monthly Spending Trend")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.xticks(rotation = 45)

    plt.savefig("static/line_chart.png", transparent=True)
    plt.close()

    if not categories:
        return render_template("dashboard.html", insights=["No data available"])

    max_category = max(categories, key = categories.get)

    insight = [
        f"Total spending: ₹{total}",
        f"Highest spending category: {max_category}"
    ]

    if categories[max_category] > total * 0.5:
        insight.append(f"Warning: You are spending too much on {max_category}!")

    return render_template("dashboard.html", insights = insight)

@app.route("/monthly_total", methods=["POST"])
def monthly_total():
    if "user" not in session:
        return redirect("/login")

    username = session["user"]
    selected_month = request.form["month"]  # format: YYYY-MM

    if not selected_month:
        return jsonify({
             "month": "",
             "total": 0
        })

    conn = sqlite3.connect("database.db")

    data = conn.execute(
        "SELECT date, amount FROM transactions WHERE username=?",
        (username,)
    ).fetchall()

    conn.close()

    total = 0

    for row in data:
        date_str = row[0]
        amount = row[1]

        if date_str.startswith(selected_month):
            total += amount

    return jsonify ({
        "month": selected_month,
        "total": total
    })

if __name__ == "__main__":
    app.run(debug = True)
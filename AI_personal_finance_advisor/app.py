from flask import Flask, render_template,request,redirect
import sqlite3
app = Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("finance.db")
        cur = conn.cursor()

        cur.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        )

        user = cur.fetchone()
        conn.close()

        if user:
            return redirect("/dashboard")
        else:
            return "Invalid Email or Password"

    return render_template("login.html")
    
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        fullname = request.form["fullname"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("finance.db")
        cur = conn.cursor()

        cur.execute("""
        INSERT INTO users(fullname, email, password)
        VALUES (?, ?, ?)
        """, (fullname, email, password))

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")
        
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/add_expense", methods=["POST"])
def add_expense():

    salary = int(request.form["salary"])
    rent = int(request.form["rent"])
    food = int(request.form["food"])
    electricity = int(request.form["electricity"])
    water = int(request.form["water"])
    internet = int(request.form["internet"])
    travel = int(request.form["travel"])
    shopping = int(request.form["shopping"])
    entertainment = int(request.form["entertainment"])
    others = int(request.form["others"])

    total_expense = (
        rent + food + electricity + water +
        internet + travel + shopping +
        entertainment + others
    )
    food_save = int(food * 0.10)
    shopping_save = int(shopping * 0.20)
    entertainment_save = int(entertainment * 0.15)
    travel_save = int(travel * 0.10)
    electricity_save = int(electricity * 0.10)

    total_possible_save = (
        food_save +
        shopping_save +
        entertainment_save +
        travel_save +
        electricity_save
    )

    expected_savings = salary - (total_expense - total_possible_save)

    savings = salary - total_expense

    suggestions = []

    if shopping > salary * 0.20:
        suggestions.append(
            f"🛍 Shopping expense is high. Reduce it by ₹{shopping - int(salary*0.20)}."
        )

    if food > salary * 0.25:
        suggestions.append(
            f"🍔 Food expense is high. Reduce it by ₹{food - int(salary*0.25)}."
        )

    if entertainment > salary * 0.10:
        suggestions.append(
            f"🎬 Entertainment expense is high. Reduce it by ₹{entertainment - int(salary*0.10)}."
        )

    if savings < 0:
        suggestions.append(
            f"⚠️ You are spending ₹{-savings} more than your monthly salary."
        )
    elif savings < salary * 0.20:
        suggestions.append(
            "💰 Try to save at least 20% of your monthly salary."
        )
    else:
        suggestions.append(
            "✅ Excellent! Your savings are healthy."
        )

    return render_template(
        "result.html",
        salary=salary,
        total_expense=total_expense,
        savings=salary-total_expense,
        food_save=food_save,
        shopping_save=shopping_save,
        entertainment_save=entertainment_save,
        travel_save=travel_save,
        electricity_save=electricity_save,
        total_possible_save=total_possible_save,
        expected_savings=expected_savings
    )

if __name__ == "__main__":
    app.run(debug=True)
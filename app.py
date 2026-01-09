from flask import Flask, render_template, request, redirect, session
from flask_mysqldb import MySQL
import config

app = Flask(__name__)
app.secret_key = "diwali_secret"

app.config.from_object(config)
mysql = MySQL(app)

# ---------------- LOGIN ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        cur = mysql.connection.cursor()
        cur.execute(
            "SELECT id FROM admins WHERE username=%s AND password=%s",
            (username, password)
        )
        admin = cur.fetchone()

        if admin:
            session["admin"] = username
            return redirect("/dashboard")
        else:
            return render_template("login.html", error="Invalid Login")

    return render_template("login.html")

# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if "admin" not in session:
        return redirect("/")

    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT p.name, pr.name, s.mrp, s.discount, s.orders, s.sold
        FROM sales s
        JOIN platforms p ON s.platform_id = p.id
        JOIN products pr ON s.product_id = pr.id
    """)
    data = cur.fetchall()

    return render_template("dashboard.html", data=data)

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)

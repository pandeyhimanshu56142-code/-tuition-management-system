from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)

# ✅ Database Path Fix
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "database.db")

# ✅ Database Create
def init_db():
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT,
        address TEXT,
        class TEXT,
        subject TEXT,
        timing TEXT,
        mode TEXT
    )
    """)
    conn.commit()
    conn.close()

init_db()   # ✅ IMPORTANT

# 🏠 Home Page
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        phone = request.form["phone"]

        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute("INSERT INTO students(name,phone) VALUES(?,?)", (name, phone))
        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("index.html")

# 📊 Admin Panel
@app.route("/admin")
def admin():
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    data = cur.fetchall()
    conn.close()

    return render_template("admin.html", students=data)

# 🚀 Run
port = int(os.environ.get("PORT", 10000))
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=port)
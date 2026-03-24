from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import sqlite3
import pyfiglet

app = Flask(__name__)
CORS(app)

# 🔹 Initialize Database
def init_db():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS designs(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            style TEXT,
            art TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# 🔹 Home Page
@app.route("/")
def home():
    return render_template("index.html")

# 🔹 Generate Art Styles
def generate_art(name, style):
    if style == "slant":
        return pyfiglet.figlet_format(name, font="slant")

    elif style == "big":
        return pyfiglet.figlet_format(name, font="big")

    elif style == "shadow":
        text = pyfiglet.figlet_format(name, font="slant")
        shadow = "\n".join(["  " + line for line in text.split("\n")])
        return text + shadow

    elif style == "double":
        return name + "\n" + name

    elif style == "boxed":
        return f"╔══════════╗\n║  {name}  ║\n╚══════════╝"

    else:
        return pyfiglet.figlet_format(name)

# 🔹 CREATE
@app.route("/design", methods=["POST"])
def create():
    data = request.json
    name = data["name"]
    style = data["style"]

    art = generate_art(name, style)

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO designs(name, style, art) VALUES (?, ?, ?)",
        (name, style, art)
    )
    conn.commit()
    conn.close()

    return jsonify({"art": art})

# 🔹 READ
@app.route("/designs", methods=["GET"])
def read():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM designs ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()

    return jsonify([
        {"id": r[0], "name": r[1], "style": r[2], "art": r[3]}
        for r in rows
    ])

# 🔹 DELETE
@app.route("/design/<int:id>", methods=["DELETE"])
def delete(id):
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM designs WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return jsonify({"msg": "deleted"})

# 🔹 Run App
if __name__ == "__main__":
    app.run(host="0.0.0.0",port=10000)
from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DB = 'students.db'

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS students
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, roll TEXT)''')
    conn.commit()
    conn.close()
@app.route('/students', methods=['GET'])
def list_students():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT id, name, roll FROM students")
    rows = c.fetchall()
    conn.close()
    return jsonify([{"id": r[0], "name": r[1], "roll": r[2]} for r in rows])

@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json() or {}
    name = data.get('name')
    roll = data.get('roll')
    if not name or not roll:
        return jsonify({"error": "name and roll required"}), 400
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("INSERT INTO students (name, roll) VALUES (?, ?)", (name, roll))
    conn.commit()
    sid = c.lastrowid
    conn.close()
    return jsonify({"id": sid, "name": name, "roll": roll}), 201

if __name__ == "__main__":
    init_db()
    app.run(debug=True)

import sqlite3
import hashlib
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')

    if not username or not password:
        return jsonify({"status": "error", "message": "Missing credentials"}), 400

    # Legacy MD5 hashing (Vulnerable)
    hashed_password = hashlib.md5(password.encode()).hexdigest()

    # Raw SQL query (Vulnerable to SQL Injection)
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = f"SELECT id, username FROM users WHERE username = '{username}' AND password = '{hashed_password}'"
    
    try:
        cursor.execute(query)
        user = cursor.fetchone()
    except Exception as e:
        return jsonify({"status": "error", "message": "Database error"}), 500
    finally:
        conn.close()

    if user:
        # Insecure session management (just returning a success message)
        return jsonify({"status": "success", "message": f"Welcome back, {user[1]}!"}), 200
    else:
        return jsonify({"status": "error", "message": "Invalid credentials"}), 401

if __name__ == '__main__':
    app.run(debug=True)

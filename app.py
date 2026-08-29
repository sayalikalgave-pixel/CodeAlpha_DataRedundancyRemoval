from flask import Flask, render_template, request, jsonify
from database import get_connection, create_table

app = Flask(__name__)

# Create database table when application starts
create_table()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/add-record", methods=["POST"])
def add_record():

    data = request.get_json()

    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    phone = data.get("phone", "").strip()
    city = data.get("city", "").strip()

    # ==============================
    # VALIDATION
    # ==============================

    if not name or not email or not phone or not city:
        return jsonify({
            "success": False,
            "status": "invalid",
            "message": "Please fill all fields."
        })


    connection = get_connection()


    # ==============================
    # 1. EXACT DUPLICATE CHECK
    # ==============================

    exact_duplicate = connection.execute("""
        SELECT * FROM records
        WHERE LOWER(name) = LOWER(?)
        AND LOWER(email) = LOWER(?)
        AND phone = ?
        AND LOWER(city) = LOWER(?)
    """, (name, email, phone, city)).fetchone()


    if exact_duplicate:

        connection.close()

        return jsonify({
            "success": False,
            "status": "duplicate",
            "message": "Duplicate record detected. This data already exists."
        })


    # ==============================
    # 2. POSSIBLE DUPLICATE CHECK
    # ==============================
    #
    # If name + phone are the same,
    # but another field is different,
    # we treat it as a possible duplicate.
    #

    possible_duplicate = connection.execute("""
        SELECT * FROM records
        WHERE LOWER(name) = LOWER(?)
        AND phone = ?
    """, (name, phone)).fetchone()


    if possible_duplicate:

        connection.close()

        return jsonify({
            "success": False,
            "status": "possible_duplicate",
            "message": (
                "Possible duplicate detected. "
                "The name and phone number already exist "
                "but some information is different. "
                "Please verify the record before adding it."
            )
        })


    # ==============================
    # 3. INSERT UNIQUE RECORD
    # ==============================

    connection.execute("""
        INSERT INTO records (name, email, phone, city)
        VALUES (?, ?, ?, ?)
    """, (name, email, phone, city))

    connection.commit()
    connection.close()


    return jsonify({
        "success": True,
        "status": "unique",
        "message": "Unique and verified record added successfully."
    })


# ==============================
# GET ALL RECORDS
# ==============================

@app.route("/records")
def get_records():

    connection = get_connection()

    records = connection.execute("""
        SELECT * FROM records
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return jsonify([
        dict(record) for record in records
    ])


# ==============================
# DATABASE STATISTICS
# ==============================

@app.route("/stats")
def get_stats():

    connection = get_connection()

    total_records = connection.execute("""
        SELECT COUNT(*) AS count
        FROM records
    """).fetchone()["count"]

    connection.close()

    return jsonify({
        "total_records": total_records
    })


# ==============================
# RUN APPLICATION
# ==============================

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, request, jsonify
import mysql.connector
from collections import Counter

app = Flask(__name__)

# MySQL database connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Rakshitha@03",
        database="split_documents"
    )

@app.route("/")
def home():
    return "API is running successfully!"

@app.route("/check-missing-pages", methods=["GET", "POST"])
def check_missing_pages():
    try:
        # If POST, get JSON body
        if request.method == "POST":
            data = request.get_json()
            if not data or "parent_id" not in data:
                return jsonify({"error": "parent_id is required"}), 400
            parent_id = int(data["parent_id"])
        else:  # If GET, get parent_id from URL parameter
            parent_id = request.args.get("parent_id", type=int)
            if parent_id is None:
                return "Error: parent_id parameter is required in URL, e.g. ?parent_id=1", 400

        # Connect to MySQL
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        query = "SELECT start_page, end_page FROM split_documents WHERE parent_id = %s ORDER BY start_page ASC"
        cursor.execute(query, (parent_id,))
        rows = cursor.fetchall()

        cursor.close()
        conn.close()

        if not rows:
            return jsonify({
                "parent_id": parent_id,
                "missing_pages": [],
                "repeated_pages": [],
                "status": "OK - No Records Found"
            })
        

        # ------------------------------------
        # 1. COUNT EACH PAGE (to find repeated)
        # ------------------------------------
        page_counter = Counter()

        for row in rows:
            for page in range(row["start_page"], row["end_page"] + 1):
                page_counter[page] += 1

        # Pages that appear more than once
        repeated_pages = sorted([p for p, count in page_counter.items() if count > 1])

        # ------------------------------------
        # 2. FIND MISSING PAGES
        # ------------------------------------
        min_page = min(row["start_page"] for row in rows)
        max_page = max(row["end_page"] for row in rows)

        all_pages = set(range(min_page, max_page + 1))
        pages_present = set(page_counter.keys())

        missing_pages = sorted(list(all_pages - pages_present))

        # ------------------------------------
        # 3. STATUS MESSAGE
        # ------------------------------------
        if not missing_pages and not repeated_pages:
            status = "OK"
        elif missing_pages and repeated_pages:
            status = "Missing & Repeated Pages Found"
        elif missing_pages:
            status = "Missing Pages Found"
        else:
            status = "Repeated Pages Found"

        # ------------------------------------
        # 4. RETURN RESPONSE
        # ------------------------------------
        return jsonify({
            "parent_id": parent_id,
            "missing_pages": missing_pages,
            "repeated_pages": repeated_pages,
            "status": status
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="@Abhishek20",
        database="campus_locator"
    )

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    search_value = request.form['search']

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT * FROM faculty
    WHERE faculty_id=%s OR faculty_name=%s
    """
    cursor.execute(query, (search_value, search_value))
    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('result.html', faculties=result)

if __name__ == '__main__':
    app.run(debug=True)

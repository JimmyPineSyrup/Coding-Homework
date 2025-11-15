from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '12345678',
    'database': 'db_registra'
}
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    first_name = request.form['first_name']
    last_name = request.form['last_name']
    birth_date = request.form['birth_date']
    email = request.form['email']

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        sql = """
            INSERT INTO tbl_student (first_name, last_name, birth_date, email)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(sql, (first_name, last_name, birth_date, email))
        conn.commit()

        cursor.close()
        conn.close()
        return "<h3>Student registered successfully!</h3><a href='/'>Back</a>"

    except mysql.connector.Error as err:
        return f"<h3>Error: {err}</h3><a href='/'>Back</a>"

if __name__ == '__main__':
    app.run(debug=True)

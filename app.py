from flask import Flask, render_template, request, redirect, url_for
import pymysql
import redis

app = Flask(__name__)

# เชื่อมต่อ Redis
redis_client = redis.Redis(host='localhost', port=6379, decode_responses=True)

# เชื่อมต่อ MySQL
db_connection = pymysql.connect(
    host='3306',
    user='root',
    password='engineer',
    
)

@app.route('/')
def index():
    cursor = db_connection.cursor()
    cursor.execute("SELECT * FROM your_table")
    data = cursor.fetchall()
    return render_template('index.html', data=data)

@app.route('/insert', methods=['POST'])
def insert():
    name = request.form['name']
    age = request.form['age']

    cursor = db_connection.cursor()
    cursor.execute("INSERT INTO your_table (name, age) VALUES (%s, %s)", (name, age))
    db_connection.commit()

    redis_client.set(f"user:{name}", age)  # แคชข้อมูลใน Redis
    return redirect(url_for('index'))

@app.route('/update', methods=['POST'])
def update():
    id = request.form['id']
    name = request.form['name']
    age = request.form['age']

    cursor = db_connection.cursor()
    cursor.execute("UPDATE your_table SET name=%s, age=%s WHERE id=%s", (name, age, id))
    db_connection.commit()

    redis_client.set(f"user:{name}", age)  # อัปเดต Redis
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete(id):
    cursor = db_connection.cursor()
    cursor.execute("DELETE FROM your_table WHERE id=%s", (id,))
    db_connection.commit()

    # ลบข้อมูลจาก Redis (ถ้ามี)
    name = f"user:{id}"  # สมมติ key ใช้ ID
    redis_client.delete(name)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)

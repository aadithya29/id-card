from flask import Flask, render_template, request, jsonify
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="todo_app"
)

cursor = db.cursor(dictionary=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_tasks')
def get_tasks():
    cursor.execute("SELECT * FROM todos")
    tasks = cursor.fetchall()
    return jsonify(tasks)

@app.route('/add_task', methods=['POST'])
def add_task():
    data = request.json
    task = data['task']

    cursor.execute("INSERT INTO todos (task) VALUES (%s)", (task,))
    db.commit()

    return jsonify({"message": "Task added"})

@app.route('/delete_task/<int:id>', methods=['DELETE'])
def delete_task(id):
    cursor.execute("DELETE FROM todos WHERE id=%s", (id,))
    db.commit()
    return jsonify({"message": "Deleted"})

@app.route('/toggle_task/<int:id>', methods=['PUT'])
def toggle_task(id):
    cursor.execute("UPDATE todos SET completed = NOT completed WHERE id=%s", (id,))
    db.commit()
    return jsonify({"message": "Updated"})

if __name__ == '__main__':
    app.run(debug=True)
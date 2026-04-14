from flask import Flask, render_template, request, redirect
from flask_mysqldb import MySQL

app = Flask(__name__)

# MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '1007'
app.config['MYSQL_DB'] = 'todo_app'

mysql = MySQL(app)


@app.route('/')
def home():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM tasks ORDER BY id DESC")
    tasks = cur.fetchall()
    cur.close()

    return render_template('index.html', tasks=tasks)


@app.route('/add', methods=['POST'])
def add_task():
    title = request.form['title']
    description = request.form['description']
    due_date = request.form['due_date']

    cur = mysql.connection.cursor()
    cur.execute(
        "INSERT INTO tasks (title, description, due_date) VALUES (%s, %s, %s)",
        (title, description, due_date)
    )
    mysql.connection.commit()
    cur.close()

    return redirect('/')

@app.route('/delete/<int:id>')
def delete_task(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM tasks WHERE id = %s", (id,))
    mysql.connection.commit()
    cur.close()

    return redirect('/')

@app.route('/complete/<int:id>')
def complete_task(id):
    cur = mysql.connection.cursor()
    cur.execute(
        "UPDATE tasks SET status = 'Completed' WHERE id = %s",
        (id,)
    )
    mysql.connection.commit()
    cur.close()

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)
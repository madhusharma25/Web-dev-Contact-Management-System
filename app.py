from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create table if not exists
def init_db():
    db = get_db()
    db.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            phone TEXT,
            email TEXT
        )
    ''')
    db.commit()

@app.route('/')
def index():
    db = get_db()
    contacts = db.execute("SELECT * FROM contacts").fetchall()
    return render_template('index.html', contacts=contacts)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        phone = request.form['phone']
        email = request.form['email']

        db = get_db()
        db.execute("INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)",
                   (name, phone, email))
        db.commit()
        return redirect(url_for('index'))

    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    db = get_db()
    contact = db.execute("SELECT * FROM contacts WHERE id=?", (id,)).fetchone()

    if request.method == 'POST':
        name = request.form['name']
        phone = request.form['phone']
        email = request.form['email']

        db.execute("UPDATE contacts SET name=?, phone=?, email=? WHERE id=?",
                   (name, phone, email, id))
        db.commit()
        return redirect(url_for('index'))

    return render_template('edit.html', contact=contact)

@app.route('/delete/<int:id>')
def delete(id):
    db = get_db()
    db.execute("DELETE FROM contacts WHERE id=?", (id,))
    db.commit()
    return redirect(url_for('index'))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os

app = Flask(__name__)

#SQLite connection
DATABASE = 'flaskcontacts.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    if not os.path.exists(DATABASE):
        conn = get_db_connection()
        conn.execute('''
            CREATE TABLE contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fullname TEXT NOT NULL,
                phone TEXT NOT NULL,
                email TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()

# Initialize database
init_db()

#settings
app.secret_key = 'mysecretkey'

@app.route('/')
def index():
    conn = get_db_connection()
    contacts = conn.execute('SELECT * FROM contacts').fetchall()
    conn.close()
    return render_template('index.html', contacts = contacts)

@app.route('/add_contact', methods=['POST'])
def add_contact():
   if request.method == 'POST':
     fullname = request.form['fullname']
     phone = request.form['phone']
     email = request.form['email']
     conn = get_db_connection()
     conn.execute('INSERT INTO contacts (fullname, phone, email) VALUES (?, ?, ?)', (fullname, phone, email))
     conn.commit()
     conn.close()
     flash('Contact added successfully')
     return redirect(url_for('index'))
        
@app.route('/edit/<id>')
def get_contact(id):
    conn = get_db_connection()
    contact = conn.execute('SELECT * FROM contacts WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('edit-contact.html', contact = contact)

@app.route('/update/<id>', methods = ['POST'])
def update_contact(id):
  if request.method == 'POST':
    fullname = request.form['fullname']
    phone = request.form['phone']
    email = request.form['email'] 
    
    conn = get_db_connection()
    conn.execute("""
    UPDATE contacts
    SET fullname = ?,
        email = ?,
        phone = ?
    WHERE id = ?
    """, (fullname, email, phone, id))
    conn.commit()
    conn.close()
    flash('Contact Updated Successfully')
    return redirect(url_for('index'))
      

@app.route('/delete/<string:id>')
def delete_contact(id):
  conn = get_db_connection()
  conn.execute('DELETE FROM contacts WHERE id = ?', (id,))
  conn.commit()
  conn.close()
  flash('Contact Removed Succesfully')
  return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True, port=3000)
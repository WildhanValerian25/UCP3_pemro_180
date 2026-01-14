# sistem manajemen internal untuk platform streaming musik 
#10.64.24.202/ password 1912/ kelasd/ TekserD-2025

import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = "songs.db"

def connectdb():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = connectdb()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS songs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            judul VARCHAR(100) NOT NULL,
            tanggal VARCHAR(100) NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def init_db():
    conn = connectdb()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS musicians (
            id_Penyanyi INTEGER PRIMARY KEY AUTOINCREMENT,
            penyanyi VARCHAR(100) NOT NULL,
            genre VARCHAR(100) NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = connectdb()
    songs = conn.execute("SELECT * FROM songs").fetchall()
    conn.close()
    return render_template('index.html', songs=songs)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        judul = request.form['judul']
        penyanyi = request.form['penyanyi']
        conn = connectdb()
        conn.execute(
            "(INSERT INTO songs, musicians) (judul, penyanyi) VALUES (?, ?)",  (judul, penyanyi))
        
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = connectdb()
    song = conn.execute(
        "SELECT * FROM songs WHERE id_Lagu = ?", (id,)
    ).fetchone()

    if not song:
        return "Lagu tidak ditemukan", 404

    if request.method == 'POST':
        judul = request.form['judul']
        penyanyi = request.form['penyanyi']
        conn.execute(
            "UPDATE songs SET judul = ?, penyanyi = ? WHERE id = ?",
            (judul, penyanyi, id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    conn.close()
    return render_template('edit.html', song=song)

@app.route('/delete/<int:id>')
def delete(id):
    conn = connectdb()
    conn.execute("DELETE FROM songs WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index.html'))

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=6006, debug=True)


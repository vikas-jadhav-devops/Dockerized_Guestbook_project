import os
from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

def get_db_connection():
    conn = psycopg2.connect(
        host='db',
        database=os.environ['POSTGRES_DB'],
        user=os.environ['POSTGRES_USER'],
        password=os.environ['POSTGRES_PASSWORD']
    )
    return conn

@app.route('/')
def index():
    return "<h1>Guestbook API</h1><p>Go to <a href='/view'>/view</a> to see entries.</p>"

@app.route('/view')
def view_entries():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        # Fetch data from the table you created in the previous step
        cur.execute('SELECT * FROM entries;')
        rows = cur.fetchall()
        cur.close()
        conn.close()
        
        # Format the data into a readable list
        if not rows:
            return "The guestbook is empty! Use 'docker exec' to insert a message."
            
        output = "<ul>"
        for row in rows:
            output += f"<li>ID: {row[0]} - Message: {row[1]}</li>"
        output += "</ul>"
        
        return f"<h2>Guestbook Entries:</h2>{output}"
    except Exception as e:
        return f"Error connecting to database: {str(e)}"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)

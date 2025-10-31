from flask import Flask, request

app = Flask(__name__)


@app.route('/subscribe', methods=['POST'])
def subscribe():
    email = request.form['email']

    # Save email to a database (SQLite example)
    import sqlite3
    conn = sqlite3.connect('subscribers.db')
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS subscribers (email TEXT)")
    c.execute("INSERT INTO subscribers (email) VALUES (?)", (email,))
    conn.commit()
    conn.close()

    return "Subscription successful!"


if __name__ == '__main__':
    app.run(debug=True)

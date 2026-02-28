from flask import Flask, render_template_string, request, redirect
import sqlite3

app = Flask(__name__)

# The Layout & Styles
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Assignment Project</title>
    <style>
        body { font-family: sans-serif; background: #f4f4f4; text-align: center; padding: 50px; }
        .box { background: white; padding: 30px; border-radius: 10px; display: inline-block; box-shadow: 0 4px 8px rgba(0,0,0,0.1); min-width: 300px; }
        nav { margin-bottom: 20px; }
        nav a { margin: 0 10px; text-decoration: none; color: #007bff; font-weight: bold; }
        input { display: block; width: 90%; margin: 10px auto; padding: 10px; }
        button { background: #28a745; color: white; border: none; padding: 10px 20px; cursor: pointer; border-radius: 5px; }
        table { width: 100%; margin-top: 20px; border-collapse: collapse; }
        th, td { border: 1px solid #ddd; padding: 8px; }
    </style>
</head>
<body>
    <nav><a href="/">Home</a> | <a href="/register">Register</a> | <a href="/view">Database</a></nav>
    <div class="box">
        {% if page == 'home' %}
            <h1>My Assignment Website</h1>
            <p>Built with Python Flask & SQLite</p>
        {% elif page == 'register' %}
            <h2>User Registration</h2>
            <form method="POST"><input name="n" placeholder="Name" required><input name="e" type="email" placeholder="Email" required><button>Submit</button></form>
        {% elif page == 'view' %}
            <h2>Stored Users</h2>
            <table><tr><th>Name</th><th>Email</th></tr>
            {% for u in users %}<tr><td>{{u[0]}}</td><td>{{u[1]}}</td></tr>{% endfor %}
            </table>
        {% endif %}
    </div>
</body>
</html>
'''

def db_query(q, arg=()):
    with sqlite3.connect("data.db") as con:
        cur = con.cursor()
        cur.execute(q, arg)
        return cur.fetchall()

@app.route('/')
def home(): return render_template_string(HTML_TEMPLATE, page='home')

@app.route('/register', methods=['GET', 'POST'])
def reg():
    if request.method == 'POST':
        db_query("INSERT INTO users VALUES (?,?)", (request.form['n'], request.form['e']))
        return redirect('/view')
    return render_template_string(HTML_TEMPLATE, page='register')

@app.route('/view')
def view():
    users = db_query("SELECT * FROM users")
    return render_template_string(HTML_TEMPLATE, page='view', users=users)

if __name__ == '__main__':
    db_query("CREATE TABLE IF NOT EXISTS users (name TEXT, email TEXT)")
    app.run(debug=True)
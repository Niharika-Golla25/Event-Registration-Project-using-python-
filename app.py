from flask import Flask, render_template, request, redirect
from models import db, Registration

app = Flask(__name__)

# 👉 DATABASE CONNECTION (THIS IS WHAT YOU ASKED)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Niha!0525@localhost/eventdb'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# create database
with app.app_context():
    db.create_all()

# Home page
@app.route('/')
def index():
    return render_template('index.html')

# Register
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        event = request.form['event']

        new_user = Registration(name=name, email=email, event=event)
        db.session.add(new_user)
        db.session.commit()

        return redirect('/success')

    return render_template('register.html')

# Success
@app.route('/success')
def success():
    return render_template('success.html')

if __name__ == '__main__':
    app.run(debug=True)
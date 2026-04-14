from flask import Flask, render_template, request, redirect, url_for, session
import pickle
import numpy as np

app = Flask(__name__)
app.secret_key = 'secret123'

users = {}

model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/register_user', methods=['POST'])
def register_user():
    users[request.form['username']] = request.form['password']
    return redirect('/')

@app.route('/login_user', methods=['POST'])
def login_user():
    if users.get(request.form['username']) == request.form['password']:
        session['user'] = request.form['username']
        return redirect('/home')
    return "Invalid Login"

@app.route('/home')
def home():
    if 'user' in session:
        return render_template('index.html')
    return redirect('/')

@app.route('/predict', methods=['POST'])
def predict():
    features = [float(x) for x in request.form.values()]
    prediction = model.predict([np.array(features)])
    result = "Fraud ❌" if prediction[0] == 1 else "Safe ✅"
    return render_template('index.html', prediction_text=result)

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')

app.run(debug=True)
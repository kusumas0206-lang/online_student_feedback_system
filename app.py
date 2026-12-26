import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

feedback_list = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    subject = request.form['subject']
    rating = request.form['rating']
    comments = request.form['comments']

    feedback = {
        'name': name,
        'subject': subject,
        'rating': rating,
        'comments': comments
    }

    feedback_list.append(feedback)

    return redirect(url_for('home'))

@app.route('/admin')
def admin():
    return render_template('admin.html', feedbacks=feedback_list)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=False)

from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
db = SQLAlchemy(app)

# Database Model
class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    amount = db.Column(db.Float)
    category = db.Column(db.String(50))
    date = db.Column(db.String(20))

# Home Route
@app.route('/')
def index():
    expenses = Expense.query.all()
    total = sum(e.amount for e in expenses)
    return render_template('index.html', expenses=expenses, total=total)

# Add Expense
@app.route('/add', methods=['POST'])
def add():
    title = request.form['title']
    amount = float(request.form['amount'])
    category = request.form['category']
    date = request.form['date']

    new_expense = Expense(
        title=title,
        amount=amount,
        category=category,
        date=date
    )

    db.session.add(new_expense)
    db.session.commit()

    return redirect('/')

# Delete Expense
@app.route('/delete/<int:id>')
def delete(id):
    expense = Expense.query.get(id)
    db.session.delete(expense)
    db.session.commit()

    return redirect('/')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
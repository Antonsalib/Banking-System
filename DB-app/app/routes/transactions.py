from flask import Blueprint, render_template, request, redirect, url_for
from .. import db
from ..models import Transaction

# Blueprint for transaction route
tp = Blueprint('transaction', __name__)

@tp.route('/', methods=['GET'])
def Transactions():
    # Fetch all users from database
    transactions = Transaction.query.all()
    if Transactions:
        return render_template('transactions.html', transactions=transactions)
    else:
        return "No transactions found"

@tp.route('/add', methods=['GET', 'POST'])
def add_transaction():
    if request.method == 'POST':
        userDetails = request.form
        account_id = userDetails['account_id']
        amount = userDetails['amount']
        transaction_date = userDetails['transaction_date']
        transaction_type = userDetails['transaction_type']
        
        # Creating new user object using SQLAlchemy
        new_customer = Transaction(
            account_id=account_id, 
            amount=amount,
            transaction_date=transaction_date,
            transaction_type=transaction_type)
        db.session.add(new_customer)
        db.session.commit()

        return redirect(url_for('transaction.Transactions'))
    return render_template('add_transaction.html')


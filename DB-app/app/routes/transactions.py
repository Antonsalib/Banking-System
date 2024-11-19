from flask import Blueprint, render_template, request, redirect
from .. import db
from ..models import Transaction, transaction_schema, transactions_schema

# Blueprint for customer routes
tp = Blueprint('transaction', __name__)

@tp.route('/Transactions')
def Transactions():
    # Fetch all users from database
    transactions = Transaction.query.all()
    if Transactions:
        return render_template('transactions.html', Transactions=transactions)
    else:
        return "No customers found"

@tp.route('/', methods=['GET', 'POST'])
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

        return redirect('/Transactions')
    return render_template('add_transaction.html')


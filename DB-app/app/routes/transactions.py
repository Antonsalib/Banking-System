from flask import Blueprint, render_template, request, redirect, url_for
from .. import db
from ..models import Transaction, Account, Customer

# Blueprint for transaction route
tp = Blueprint('transaction', __name__)

@tp.route('/', methods=['GET'])
def Transactions():
    # Fetch all users from database
    # Fetch accounts with customer details using a join
    transactions = db.session.query(
        Transaction.transaction_id.label('transaction_id'),
        Transaction.amount.label('amount'),
        Transaction.transaction_date.label('transaction_date'),
        Transaction.transaction_type.label('transaction_type'),
        Customer.first_name.label('first_name'),
        Customer.last_name.label('last_name')
    ).join(Account, Transaction.account_id == Account.account_id) \
    .join(Customer, Account.customer_id == Customer.customer_id).all()
   
    return render_template('transactions.html', transactions=transactions)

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


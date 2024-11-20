from flask import Blueprint, render_template, request, redirect
from .. import db
from ..models import Accounts, accounts_schema, accounts_schema

# Blueprint for customer routes
tp = Blueprint('accounts', __name__)

@tp.route('/Accounts')
def Accounts():
    # Fetch all users from database
    accounts = Accounts.query.all()
    if Accounts:
        return render_template('Accounts.html', Accounts=accounts)
    else:
        return "No customers found"

@tp.route('/', methods=['GET', 'POST'])
def add_accounts():
    if request.method == 'POST':
        userDetails = request.form
        account_id = userDetails['account_id']
        customer_id = userDetails['customer_id']
        balance = userDetails['balance']
        account_status = userDetails['account_status']
        account_type = userDetails['account_type']
        
        # Creating new user object using SQLAlchemy
        new_customer = Accounts(
            account_id=account_id, 
            customer_id=customer_id,
            balance=balance,
            account_status=account_status,
            account_type=account_type)
        db.session.add(new_customer)
        db.session.commit()

        return redirect('/Accounts')
    return render_template('add_accounts.html')

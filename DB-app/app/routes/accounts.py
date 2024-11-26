from flask import Blueprint, render_template, request, redirect, url_for
from .. import db
from ..models import Account, Customer

# Blueprint for accounts routes
an = Blueprint('account', __name__)

@an.route('/', methods=['GET'])
def Accounts():
    # Fetch accounts with customer details using a join
    accounts = db.session.query(
        Account.account_id.label('account_id'),
        Account.balance.label('balance'),
        Account.account_status.label('account_status'),
        Account.account_type.label('account_type'),
        Customer.first_name.label('first_name'),
        Customer.last_name.label('last_name')
    ).join(Customer, Account.customer_id == Customer.customer_id).all()

    if accounts:
        return render_template('accounts.html', accounts=accounts)
    else:
        return "No accounts found"

@an.route('/add', methods=['GET', 'POST'])
def add_account():
    if request.method == 'POST':
        userDetails = request.form
        customer_id = userDetails['customer_id']
        balance = userDetails['balance']
        account_status = userDetails['account_status']
        account_type = userDetails['account_type']
        
        # Creating new account object using SQLAlchemy
        new_account = Account( 
            customer_id=customer_id,
            balance=balance,
            account_status=account_status,
            account_type=account_type)
        db.session.add(new_account)
        db.session.commit()

        return redirect(url_for('account.Accounts'))
    return render_template('add_account.html')



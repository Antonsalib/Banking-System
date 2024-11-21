from flask import Blueprint, render_template, request, redirect, url_for
from .. import db
from ..models import Account

# Blueprint for customer routes
ap = Blueprint('account', __name__)

@ap.route('/Account')
def Account():
    # Fetch all users from database
    account = Account.query.all()
    if Account:
        return render_template('Account.html', Account=account)
    else:
        return "No customers found"

@ap.route('/', methods=['GET', 'POST'])
def add_accounts():
    if request.method == 'POST':
        userDetails = request.form
        account_id = userDetails['account_id']
        customer_id = userDetails['customer_id']
        balance = userDetails['balance']
        account_status = userDetails['account_status']
        account_type = userDetails['account_type']
        
        # Creating new user object using SQLAlchemy
        new_customer = Account(
            account_id=account_id, 
            customer_id=customer_id,
            balance=balance,
            account_status=account_status,
            account_type=account_type)
        db.session.add(new_customer)
        db.session.commit()

        return redirect(url_for('account.Account'))
    return render_template('add_account.html')

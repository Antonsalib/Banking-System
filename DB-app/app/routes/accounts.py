from flask import Blueprint, render_template, request, redirect, url_for
from .. import db
from ..models import Account

# Blueprint for customer routes
ap = Blueprint('account', __name__)

@ap.route('/Accounts')
def Accounts():
    # Fetch all users from database
    accounts = Account.query.all()
    if Accounts:
        return render_template('accounts.html', accounts=account)
    else:
        return "No account found"

@ap.route('/', methods=['GET', 'POST'])
def add_account():
    if request.method == 'POST':
        userDetails = request.form
        account_id = userDetails['account_id']
        customer_id = userDetails['customer_id']
        balance = userDetails['balance']
        account_status = userDetails['account_status']
        account_type = userDetails['account_type']
        
        # Creating new user object using SQLAlchemy
        new_account = Account(
            account_id=account_id, 
            customer_id=customer_id,
            balance=balance,
            account_status=account_status,
            account_type=account_type)
        db.session.add(new_account)
        db.session.commit()

        return redirect(url_for('account.Accounts'))
    return render_template('add_account.html')

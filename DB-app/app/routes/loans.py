from flask import Blueprint, render_template, request, redirect, url_for
from .. import db
from ..models import Loan

# Blueprint for customer routes
ln = Blueprint('loan', __name__)

@ln.route('/', methods=['GET'])
def Loans():
    # Fetch all loans from database
    loans = Loan.query.all()
    if Loans:
        return render_template('loans.html', loans=loans)
    else:
        return "No loans found"

@ln.route('/add', methods=['GET', 'POST'])
def add_loan():
    if request.method == 'POST':
        userDetails = request.form
        customer_id = userDetails['customer_id']
        loan_amount = userDetails['loan_amount']
        interest_rate = userDetails['interest_rate']
        loan_status = userDetails['loan_status']
        
        # Creating new user object using SQLAlchemy
        new_loan = Loan( 
            customer_id=customer_id,
            loan_amount=loan_amount,
            interest_rate=interest_rate,
            loan_status=loan_status)
        db.session.add(new_loan)
        db.session.commit()

        return redirect(url_for('loans.Loans'))
    return render_template('add_loan.html')


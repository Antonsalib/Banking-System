from flask import Blueprint, render_template, request, redirect, url_for
from .. import db
from ..models import Loan, Customer

# Blueprint for loan routes
ln = Blueprint('loan', __name__)

@ln.route('/', methods=['GET'])
def Loans():
    # Fetch loans with customer details using a join
    loans = db.session.query(
        Loan.loan_id.label('loan_id'),
        Loan.loan_amount.label('loan_amount'),
        Loan.interest_rate.label('interest_rate'),
        Loan.loan_status.label('loan_status'),
        Customer.first_name.label('first_name'),
        Customer.last_name.label('last_name')
    ).join(Customer, Loan.customer_id == Customer.customer_id).all()

    if loans:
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
        
        # Creating new loan object using SQLAlchemy
        new_loan = Loan( 
            customer_id=customer_id,
            loan_amount=loan_amount,
            interest_rate=interest_rate,
            loan_status=loan_status)
        db.session.add(new_loan)
        db.session.commit()

        return redirect(url_for('loan.Loans'))
    return render_template('add_loan.html')

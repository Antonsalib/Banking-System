from flask import Blueprint, render_template, request, redirect, url_for
from .. import db
from ..models import Customer

# Blueprint for customer routes
bp = Blueprint('customer', __name__)

@bp.route('/', methods=['GET'])
def Customers():
    # Fetch all users from database
    customers = Customer.query.all()
    if Customers:
        return render_template('customers.html', customers=customers)
    else:
        return "No customers found"

@bp.route('/add', methods=['GET', 'POST'])
def add_customer():
    if request.method == 'POST':
        userDetails = request.form
        first_name = userDetails['first_name']
        last_name = userDetails['last_name']
        email = userDetails['email']
        phone_number = userDetails['phone_number']
        address = userDetails['address']
        
        # Creating new user object using SQLAlchemy
        new_customer = Customer(
            first_name=first_name, 
            last_name=last_name,
            email=email,
            phone_number=phone_number,
            address=address)
        db.session.add(new_customer)
        db.session.commit()

        return redirect(url_for('customer.Customers'))
    return render_template('add_customer.html')


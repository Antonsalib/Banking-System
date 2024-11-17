from flask import Blueprint, render_template, request, redirect
from .. import db
from ..models import Customer, customer_schema, customers_schema

# Blueprint for customer routes
bp = Blueprint('customer', __name__)

@bp.route('/', methods=['GET', 'POST'])
def index():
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

        return redirect('/Customers')
    return render_template('index.html')

@bp.route('/Customers')
def Customers():
    # Fetch all users from database
    customers = Customer.query.all()
    if Customers:
        return render_template('customers.html', Customers=customers)
    else:
        return "No customers found"


from sqlalchemy import func
from models.schemas import Customer
from core import ma, db

def get_customer(): 
    all_customer = Customer.query.all()
    return customer_schema.dump(all_customer)

def add_customer(FirstName, LastName, Address, Email, PhoneNumber):
    a = customer(FirstName=FirstName, LastName=LastName, Address=Address, Email=Email, PhoneNumber=PhoneNumber)
    db.session.add(a)
    db.session.commit()

def delete_customer(id):
	# Deletes the data on the basis of unique id and 
	# redirects to home page
	data = Customer.query.get(id)
	db.session.delete(data)
	db.session.commit()
     
class CustomerSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Customer

customer_schema = CustomerSchema()
customer_schema = CustomerSchema(many=True)


from . import db
from flask_marshmallow import Marshmallow

# Initialize Marshmallow
ma = Marshmallow()

# Define the User model
class Customer(db.Model):
    __tablename__ = 'Customers' 
    customer_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    first_name = db.Column(db.String(60), nullable=False)
    last_name = db.Column(db.String(60), nullable=False)
    email = db.Column(db.String(60), nullable=False, unique=True)
    phone_number = db.Column(db.String(13), nullable=False)
    address = db.Column(db.String(50), nullable=False)

    def __init__(self, first_name, last_name, email, phone_number, address):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone_number = phone_number
        self.address = address

# Define the Marshmallow schema for User
class CustomerSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Customer

# Initialize the schema
customer_schema = CustomerSchema()
customers_schema = CustomerSchema(many=True)

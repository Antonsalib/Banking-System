from models.schemas import CustomerInfo
from core import ma, db

def get_customer_info():
     data = CustomerInfo.query.all()
     return Customer_info_schema.dump(data)

class CustomerInfoSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = CustomerInfo

actor_info_schema = CustomerInfoSchema()
actors_info_schema = CustomerInfoSchema(many=True)
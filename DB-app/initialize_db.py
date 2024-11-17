from core import db
from models import Customer, Accounts, Transaction, Loan, TransactionCard  # import your models

# Create all tables in the database
db.create_all()
print("Database tables created successfully.")

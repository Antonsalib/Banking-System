from sqlalchemy import DateTime
from core import db
from sqlalchemy.sql import func

# Models
class Customer(db.Model):
 
    CustomerID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    FirstName = db.Column(db.String(60), nullable=False)
    LastName = db.Column(db.String(60), nullable=False)
    Email = db.Column(db.String(60), nullable=False, unique=True)
    PhoneNumber = db.Column(db.String(13), nullable=False)
    Address = db.Column(db.String(50), nullable=False)
    last_update = db.Column(db.DateTime(timezone=True), onupdate=func.now())
 
    def __repr__(self):
        return f"CustomerID: {self.CustomerID}, FirstName: {self.FirstName}, LastName: {self.LastName},
        Email: {self.Email}, PhoneNumber: {self.PhoneNumber}, Address: {self.Address}"
    
class Accounts(db.Model):

    AccountID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    CustomerID = db.Column(db.Integer, foreign_key=True('Customer.CustomerID'), nullable=False)
    Balance = db.Column(db.Float, nullable=False)
    AccountStatus = db.Column(db.Boolean, nullable=False)
    AccountType = db.Column(db.String(40), nullable=False)

    def __repr__(self):
        return f"AccountID: {self.AccountID}, CustomerID: {self.CustomerID}, 
        Balance: {self.Balance}, AccountStatus: {self.AccountStatus}, AccountType: {self.AccountType}"
    
class Transaction(db.Model):

    TransactionID = db.Column(db.Integer, primary_key=True)
    Account_ID = db.Column(db.Integer, foreign_key=True('Accounts.AccountID'), nullable=False)
    Amount = db.Column(db.Float, nullable=False)
    TransactionDate = db.Column(db.Date, nullable=False)
    CardType_ID = db.Column(db.Integer, foreign_key=True('CardType.CardType_ID'), nullable=True)

    def __repr__(self):
        return (f"TransactionID: {self.TransactionID}, Account_ID: {self.Account_ID}, "
                f"Amount: {self.Amount}, TransactionDate: {self.TransactionDate}, "
                f"CardType_ID: {self.CardType_ID}")
    
class CardType(db.Model):
 
    CardType_ID = db.Column(db.Integer, primary_key=True)
    CardType_Name = db.Column(db.String(20), nullable=False)
 
    def __repr__(self):
        return f"CardType_ID: {self.CardType_ID}, CardType_Name: {self.CardType_Name}"

class Loan(db.Model):
 
    LoanID  = db.Column(db.Integer, primary_key=True)
    LoanAmount = db.Column(db.Decimal(15,2), nullable=False)
    InterestRate = db.Column(db.Decimal(4,2), nullable=False)
    CustomerID = db.Column(db.Integer, foreign_key=True('Customer.CustomerID'),nullable=False)
    LoanStatus = db.Column(db.String(20), nullable=False)

    def __repr__(self):
        return f"LoanID: {self.LoanID}, LoanAmount: {self.LoanAmount}, 
        InterestRate: {self.InterestRate}, CustomerID: {self.CustomerID}, LoanStatus: {self.LoanStatus}"
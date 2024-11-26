from flask import Blueprint, render_template, request, redirect, url_for
from .. import db
from ..models import TransactionCard

# Blueprint for Transaction Card routes
tc = Blueprint('transactionCard', __name__)

@tc.route('/', methods=['GET'])
def TransactionCards():

    if TransactionCards:
        return render_template('transaction_cards.html',TransactionCard=TransactionCard)
    else:
        return "No Transaction Cards found"

@tc.route('/add', methods=['GET', 'POST'])
def add_transaction_card():
    if request.method == 'POST':
        userDetails = request.form
        transaction_id = userDetails['transaction_id']
        card_type = userDetails['card_type']
        
        # Creating new Transaction card object using SQLAlchemy
        new_transaction_card = TransactionCard( 
            transaction_id=transaction_id,
            card_type=card_type)
        db.session.add(new_transaction_card)
        db.session.commit()

        return redirect(url_for('transaction_card.TransactionCards'))
    return render_template('add_transaction_card.html')
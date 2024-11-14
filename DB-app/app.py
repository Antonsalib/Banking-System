from core import app
from flask import redirect, request 
from flask.templating import render_template
from models import Customer

# A decorator used to tell the application 
# which URL is associated with which function 
@app.route('/hello')	 
def hello(): 
	return 'HELLO'

# APP ROUTE TO GET RESULTS FOR SELECT QUERY 
@app.route('/get_customer', methods=['GET','POST']) 
def get_results(): 
    customer = Customer.get_customer()  
    return customer 

# APP ROUTE TO RENDER HOME PAGE WITH LIST OF CUSTOMERS
@app.route('/')
def index():
	# Query all data and then pass it to the template
	customer = Customer.get_customer()
	return render_template('customer_index.html', customer=customer)

# APP ROUTE TO RENDER FORM TO ADD CUSTOMER DATA
@app.route('/add_customer')
def add_data():
	return render_template('add_customer.html')

# APP ROUTE TO CALL FUNCTION TO ADD CUSTOMER
@app.route('/add_customer', methods=["POST"])
def add_customer():
	
	# In this function we will input data from the 
	# form page and store it in our database.
	# Remember that inside the get the name should
	# exactly be the same as that in the html
	# input fields
	FirstName = request.form.get("FirstName")
	LastName = request.form.get("LastName")
	Address = request.form.get("Address")
	Email = request.form.get("Email")
	PhoneNumber = request.form.get("PhoneNumber")

	# call model function that will store data as a row in our datatable
	if FirstName != '' and LastName != '' and Address != '' and Email != '' and PhoneNumber != '':
		Customer.add_customer(FirstName, LastName, Address, Email, PhoneNumber)
		return redirect('/')
	else:
		return redirect('/')

# APP ROUTE TO CALL FUNCTION TO DELETE CUSTOMER
@app.route('/delete/<int:id>')
def delete_customer(CustomerID):
	# Deletes the data on the basis of unique id and 
	# redirects to home page
	Customer.delete_customer(CustomerID)
	return redirect('/')

# APP ROUTE TO CALL FUNCTION TO RETRIEVE AND RETURN CUSTOMER INFO
@app.route('/customer_info')
def get_customer_info():
	return CustomerInfo.get_customer_info()

if __name__=='__main__': 
    app.run(port=8000, debug=True) 



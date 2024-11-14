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
@app.route('/get_actors', methods=['GET','POST']) 
def get_results(): 
    actors = Actor.get_actors()  
    return actors 

# APP ROUTE TO RENDER HOME PAGE WITH LIST OF ACTORS
@app.route('/')
def index():
	# Query all data and then pass it to the template
	actors = Actor.get_actors()
	return render_template('index.html', actors=actors)

# APP ROUTE TO RENDER FORM TO ADD ACTOR DATA
@app.route('/add_customer')
def add_data():
	return render_template('add_actor.html')

# APP ROUTE TO CALL FUNCTION TO ADD ACTOR
@app.route('/add_customer', methods=["POST"])
def add_actor():
	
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

# APP ROUTE TO CALL FUNCTION TO DELETE ACTOR
@app.route('/delete/<int:id>')
def delete_actor(id):
	# Deletes the data on the basis of unique id and 
	# redirects to home page
	Actor.delete_actor(id)
	return redirect('/')

# APP ROUTE TO CALL FUNCTION TO RETRIEVE AND RETURN ACTOR INFO
@app.route('/actor_info')
def get_actor_info():
	return ActorInfo.get_actor_info()

if __name__=='__main__': 
    app.run(port=8000, debug=True) 



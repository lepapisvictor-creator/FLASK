# import flask
from flask import  * 

# initialize the app 
app = Flask(__name__)


# define your route/endpoint 
@app.route("/api/home")
# define your function 
def   home()  :
    return  "welcome home"


@app.route("/api/products")
def  products()  :
    return "Welcome to our products"

@app.route("/api/services")
def  services()  :
    return  "Welcome to our services"

@app.route("/api/contact")
def  contact() :
    return  "This are our contacts"

@app.route("/api/calc"  , methods= ["post"])
def    cal()  :
    num1 = request.form["num1"]
    num2 = request.form["num2"]
    answer = int(num1) + int(num2) 
    return jsonify({  "sum" : answer})

























# run the app 
app.run(debug=True)
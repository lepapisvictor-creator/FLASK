# import flask 
from flask import * 
import pymysql 
import os
#  initialize the app 

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = "static/images"

# add appliances 
# define your route/endpoint 
@app.route("/api/add_appliances"  ,methods = ["POST"])
# define your function 
def   addappliances()  :
    # get apppliances inputs 
    appliance_id = request.form["appliance_id"]
    appliance_name = request.form ("appliance_name")
    appliance_brand = request.form["appliance_brand"]
    appliance_powerating = request.form["appliance_powerarting"]
    appliance_category = request.form["appliance_category"]
    appliance_weight = request.form ["appliance_weight"]
    appliance_price = request.form["appliance_price"]
    appliance_stock = request.form["appliance_stock"]
    appliance_waranty= request.form["appliance_waranty"]
    appliance_photo = request.files ["appliance_photo"]

    # connection to database 
    connection = pymysql.connection (host="localhost",user = "root",password = "",database = "kifarusokogarden")
    # define your cursor 
    cursor= connection .cursor ()
    # define sql to insert 
    sql = "insert into appliances(appliance_id,appliance_name,appliance_brand,appliance_powerating,appliance_category,appliance_weight,appliance_price,appliance_stock,appliance_waranty,appliance_photo)  values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
    # define your data 
    data = (appliance_id,appliance_brand,appliance_name,appliance_photo,appliance_powerating,appliance_price,appliance_stock,appliance_weight,appliance_waranty,appliance_category)
    # execute/run querry
    cursor.execute(data,sql)
    # commit/save changes 
    connection.commit()
    # return response to the user 
    return jsonify({"message" : "product added successful"})






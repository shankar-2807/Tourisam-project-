from flask import render_template,redirect,request,url_for
import mysql.connector 
from werkzeug.utils import secure_filename

con = mysql.connector.connect(host="localhost",user="root",password="shankar@2807",database='Brajtour')


def addPlace():
    if request.method == "GET":
        sql = "select * from place"
        cursor = con.cursor()
        cursor.execute(sql)
        cats = cursor.fetchall()
        return render_template("addPlace.html",cats = cats)    
    else:        
        place_name = request.form.get("place_name")
        price = request.form.get("price")
        description = request.form.get("description")     
        place_id = request.form.get("place_id")   
        f = request.files['image_url'] 
        filename = secure_filename(f.filename)
        filename = "static/Images/"+f.filename
        #f.save(filename) 
        image_url ="Images/"+ f.filename
        sql = "insert into Place (place_name,price,description,image_url,place_id) values (%s,%s,%s,%s,%s)"
        val = (place_name,price,description,image_url,place_id)
        cursor = con.cursor()
        #cursor.execute(sql,val)
        con.commit()
        return "Place Added.."
        
    
def showAllPlaces():
    sql = "select * from cake_cat_vw"
    cursor = con.cursor()
    cursor.execute(sql)
    places = cursor.fetchall()
    return render_template("showAllPlaces.html",places=places)




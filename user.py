from flask import render_template,request,redirect,url_for,session
import mysql.connector 

con = mysql.connector.connect(host="localhost",user="root",password="shankar@2807",database='Brajtour')


def homepage():
    cursor =con.cursor()
    sql = "select * from destination"
    cursor.execute(sql)
    dest = cursor.fetchall()

    sql = "select * from place"
    cursor.execute(sql)
    places = cursor.fetchall()

    return render_template("homepage.html",dest=dest,places=places)



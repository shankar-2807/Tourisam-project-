from flask import render_template,redirect,request,url_for
import mysql.connector 

con = mysql.connector.connect(host="localhost",user="root",password="shankar@2807",database='Brajtour')


def addDestination():
    if request.method == "GET":
        return render_template("addDestination.html")
    else:
        dname = request.form.get("dname")
        sql = "insert into Destination (dname) values (%s)"
        val = (dname,)
        cursor =  con.cursor()
        cursor.execute(sql,val)
        con.commit()
        #url_for will return the url based on method name
        return redirect(url_for("showAllDestination"))
    
def showAllDestination():
    sql = "select * from destination"
    cursor = con.cursor()
    cursor.execute(sql)
    cats = cursor.fetchall()
    return render_template("showAllDestinations.html",cats=cats)

def deleteDestination(did):
    if request.method == "GET":
        return render_template("deleteDestination.html")
    else:
        action = request.form.get("action")
        print(action)
        if action == "Yes":
            sql = "DELETE from Destination where did=%s"
            val = (did,)
            cursor = con.cursor()
            cursor.execute(sql,val)
            con.commit()
        else:
            return "Hello"
        return redirect(url_for("showAllDestination"))

def editDestination(did):
    if request.method == "GET":
        sql = "select * from destination where did=%s"
        val = (did,)
        cursor = con.cursor()
        cursor.execute(sql,val)
        cat = cursor.fetchone()        
        return render_template("editDestination.html",cat=cat)
    else:
        dname = request.form.get("dname")
        sql = "update Destination set dname=%s where did=%s"
        val = (dname,did)
        cursor = con.cursor()
        cursor.execute(sql,val)
        con.commit()
        return redirect(url_for("showAllDestination"))


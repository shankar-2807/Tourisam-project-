from main import app
import destination_op as cat
import place_op as cake
import admin
import user

###-------------Category-------------------##
app.add_url_rule("/addDestination",view_func=cat.addDestination,methods=["GET","POST"])
app.add_url_rule("/showAllDestination",view_func=cat.showAllDestination)
app.add_url_rule("/deleteDestination/<did>",view_func=cat.deleteDestination,methods=["GET","POST"])
app.add_url_rule("/editDestination/<did>",view_func=cat.editDestination,methods=["GET","POST"])

#-------------------Cake-------------------
app.add_url_rule("/addPlace",view_func=cake.addPlace,methods=["GET","POST"])
app.add_url_rule("/showAllPlaces",view_func=cake.showAllPlaces)
# ----------------------Admin-------------------
app.add_url_rule("/adminLogin",view_func=admin.adminlogin,methods=["GET","POST"])
app.add_url_rule("/adminDashboard",view_func=admin.adminDashboard)

#--------------User-----------------

app.add_url_rule("/",view_func=user.homepage)
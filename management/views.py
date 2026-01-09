from django.contrib import messages
from django.core.paginator import Paginator
from django.shortcuts import render, redirect
from .models import *

# Create your views here.
def register(request):
    return render(request,"register.html")

def fetchformdata(request):
    #form to variable
    name=request.POST.get("name")
    email=request.POST.get("email")
    phone=request.POST.get("phone")
    password=request.POST.get("password")
    address=request.POST.get("address")
    gender=request.POST.get("gender")
    role=request.POST.get("role")
    profilepicture=request.FILES["dp"]

    #check email in database
    #if available ==> account already exists , please log in now
    #else ==> insert query into model , show successs message
    if registermodel.objects.filter(email=email,phone=phone).exists():
        messages.error(request, "Account already exists, please login now.")
        return render(request, "login.html")
    else:
        registermodel.objects.all()

 #inser query
    insertquery=registermodel(name=name,email=email,phone=phone,password=password,address=address,gender=gender,role=role,profilepicture=profilepicture)
    insertquery.save()
    messages.success(request,"Registered Successfully!")
    return render(request,"login.html")

def login(request):
    return render(request,"login.html")

def logindata(request):
    identifier=request.POST.get("email")
    password=request.POST.get("password")

    try:

            if '@' in identifier:
                userdata = registermodel.objects.get(email=identifier, password=password)
            else:
                userdata = registermodel.objects.get(phone=identifier, password=password)
            print(userdata)


            request.session["log_id"]=userdata.id
            request.session["log_name"]=userdata.name
            request.session["log_email"]=userdata.email
            request.session["log_role"] = userdata.role
            request.session["profile_picture"] = userdata.profilepicture.url

            print("session name:",request.session["log_name"])
            return redirect("/showproducts")

    except:
        messages.error(request, "Invalid Credentials!!")
        return render(request, "login.html")

def logout(request):
    try:
        del request.session["log_id"]
        del request.session["log_name"]
        del request.session["log_email"]
        del request.session["log_role"]
        del request.session["profile_picture"]

    except:
        pass
    return redirect("/login")

def showproducts(request):
    fetchdata = Product.objects.all()
    fetchcatdata = Category.objects.all()

    # Pagination
    paginator = Paginator(fetchdata, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Fetch the user's profile if logged in
    user_profile = None
    if request.session.get("log_id"):
        try:
            user_profile = registermodel.objects.get(user_id=request.session["log_id"])
        except :
            user_profile = None

    context = {
        "data": page_obj,
        "paginator": paginator,
        "user_profile": user_profile,
        "catdata": fetchcatdata

    }
    return render(request, "showproducts.html", context)


def singleproducts(request,id):
    fetchdata = Product.objects.get(id=id)
    fetchproduct=productimage.objects.filter(productid=id)
    context = {
        "data": fetchdata,
        "images":fetchproduct
    }
    return render(request,"singleproducts.html",context)

def addproduct(request):
    if request.session.get("log_role") != 'admin':
        messages.error(request, "You do not have permission to add products.")
        return redirect("/showproducts")
    fetchcatdata = Category.objects.all()
    fetchdata = Category.objects.all()
    context = {
        "data": fetchdata,
        "catdata": fetchcatdata,

    }
    fetchproduct = Product.objects.all()
    print(fetchproduct)

    return render(request,"addproduct.html",context)

def insertproduct(request):
    name = request.POST.get('name')
    category = request.POST.get('category')
    image = request.FILES['image']
    price = request.POST.get('price')
    description = request.POST.get('description')
    status = request.POST.get('status')


    insertquery = Product(name=name, category=Category(id=category), image=image, price=price, description=description,
                          status=status,admin=registermodel(id=request.session["log_id"]))
    messages.success(request, "Add Product successfully!")
    insertquery.save()

    return redirect('/showproducts')

def manageproduct(request):
    adminid_loggedin=request.session["log_id"]
    fetchdata=Product.objects.filter(admin=adminid_loggedin)
    fetchcatdata = Category.objects.all()

    context={
        "data":fetchdata,
        "catdata": fetchcatdata,
    }
    return render(request,"manageproduct.html",context)

def manageinsertproduct(request):
    productid = request.POST.get('productid')

    pimage = request.FILES['pimage']
    insertquery = productimage( productid=Product(id=productid),pimage=pimage)
    messages.success(request, "Add Image successfully!")
    insertquery.save()

    return redirect("/showproducts")

def deleteproduct(request,id):
    Product.objects.get(id=id).delete()
    messages.success(request,"Iteam Deleted")
    return redirect("/manageproduct")

def editproduct(request,id):
    print(id)
    fetchdata = Product.objects.get(id=id)
    fetchcategory = Category.objects.all().order_by('id')

    context = {
        "data": fetchdata,
        "category": fetchcategory
    }
    return render(request,"editproduct.html",context)


def updateproduct(request):
    name = request.POST.get("name")
    category = request.POST.get("category")
    price = request.POST.get("price")
    description = request.POST.get("description")
    status = request.POST.get("status")
    pid = request.POST.get("pid")

    # Fetch the existing product
    fetchdata = Product.objects.get(id=pid)

    # Update fields
    fetchdata.name = name
    fetchdata.category = Category(id=category)
    fetchdata.price = price
    fetchdata.description = description
    fetchdata.status = status

    # Check if a new image is uploaded
    fetchdata.image = request.FILES.get('image', fetchdata.image)

    # Save the updated product
    fetchdata.save()
    messages.success(request, "Updated Successfully")
    return redirect("/manageproduct")


def cateviseproduct(request,id):
    fetchcatdata = Category.objects.all()
    catdata = Category.objects.get(id=id)
    fetchdata = Product.objects.filter(category_id=id)
    context = {
        "data":fetchdata,
        "catdata":fetchcatdata,
        "id":catdata.name
    }
    return render(request,"cateviseproduct.html",context)


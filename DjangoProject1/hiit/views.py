from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Students
from .models import Staff
# Create your views here.
#our first view to return a simple response
def myFirstView(request):
    home_page = loader.get_template("home.html")
    return HttpResponse(home_page.render()) 

#creating my second view
def about_us(request):
    students = Students.objects.all().values()
    staffs = Staff.objects.all().values()
    if request.method == "POST":
    # handle the delete student request here
        student_id = request.POST.get("studentId")
        student = Students.objects.get(id=student_id)
        student.delete()
        return render(request, "aboutus.html", {"msg":"student record deleted successful","students":students, "staffs":staffs})
    else: 
        about_us = loader.get_template("aboutus.html")
        return HttpResponse(about_us.render({"students":students, "staffs":staffs}, request))
    

def contact_us(request):
    contact_us = loader.get_template("contactus.html")
    return HttpResponse(contact_us.render())

def signup(request):
    #checking for post request
    if request.method == "POST":
        print("form data has been recieved for procesing")
        #handle the form data here
        username = request.POST.get("name")
        email = request.POST.get("email")
        phone_number = request.POST.get("phone")
        gender = request.POST.get("gender")
        country = request.POST.get("country")
        # print(f'{username} | {email} | {phone_number} | {gender} | {country}')
        #save the values to students to the db
        #create instance of students model
        student = Students(name=username, email=email, phone=phone_number, gender=gender,country=country)
        student.save() 
        return render(request, "signup.html", {"msg":"registration was successful"})
    else:   
        signup_template = loader.get_template("signup.html")
        return HttpResponse(signup_template.render({}, request))

def land_page(request):
    indexPage = loader.get_template("index.html")
    return HttpResponse(indexPage.render())

# def processFormData(request):
#     # print(request.method)
#     if request.method == "POST":
#         #handle the form data here
#         username = request.POST.get("name")
#         email = request.POST.get("email")
#         phone_number = request.POST.get("phone")
#         gender = request.POST.get("gender")
#         country = request.POST.get("country")
#         # print(f'{username} | {email} | {phone_number} | {gender} | {country}')
#         #save the values to students to the db
#         #create instance of students model
#         student = Students(name=username, email=email, phone=phone_number, gender=gender,country=country)
#         student.save()
#         return HttpResponse("Form data has been processed")
#     else:
#         return HttpResponse("Something went wrong. try again later")
    
def processStaffData(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        staffID = request.POST.get("staff_id")
        homeAddress = request.POST.get("home_address")
        designation = request.POST.get("designation")

        staff = Staff(name=name, email=email, phone=phone, home_address=homeAddress, staffId=staffID, designation=designation)
        staff.save()
        return HttpResponse(("data was sent successfully"))
    else:
        return HttpResponse("something went wrong, try again")
    
#view to delete a record
# def deleteRecord(request):
#     #getting the student id from the form buttom
    # student_id = request.POST.get("studentId")
    # if student_id != "":
    #     #deleting the student from the db
    #     student = Students.objects.get(id=student_id)
    #     student.delete()
    #     return render(request, "aboutus.html", {"msg":"student record deleted successful"})
    # else:
    #     return HttpResponse(f"{student.name} does not exist")

#function to handle edit student route
def editStudent(request, id):
    # print(id)
    edit_form = loader.get_template("edit_student.html")
    student = Students.objects.get(id=id)
    # print(student.name)
    #returning http response
    return HttpResponse(edit_form.render({"student":student}, request))

#function to update student details
def processEditRequest(request):
    id = request.POST.get("id")
    username = request.POST.get("name")
    email = request.POST.get("email")
    phone_number = request.POST.get("phone")
    country = request.POST.get("country")
    #load student with the id record
    student = Students.objects.get(id=id)
    #reset the student details
    student.name = username
    student.email = email
    student.phone = phone_number
    student.country = country
    #save the new data to the db
    student.save()
    # return HttpResponse("1 record has been modified.")
    return render(request, "edit_student.html", {"msg":f"{username} record was edited successfully"})

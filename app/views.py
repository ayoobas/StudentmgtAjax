from django.shortcuts import render, redirect
from .models import Students
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login, logout
from django.template.loader import render_to_string
from django.contrib import messages
from django.contrib.auth.decorators import login_required


# Create your views here.
def home(request):
    user = request.user
    return render(request, "login.html")

	
# @csrf_exempt
def save_student(request):
    if request.method == "POST":
        sid = request.POST.get("stuid")
        name = request.POST.get('name')
        email = request.POST.get('email')
        course = request.POST.get('course')

        if sid == "":
            student = Students(name = name , email = email , course = course )
        else:
            student = Students(id = sid, name = name , email= email, course = course) #works for edit
        student.save()

        student_val =Students.objects.values() #values is used because we want 
        student_data = list(student_val)      #to get the values returned and covert it to a list
        print("student_data_", student_data)
        return JsonResponse({"status": "saved", "student_data":student_data})
    else: 
        return JsonResponse({"status": "Not saved"})




    # For delete function
def delete_student(request):
     if request.method == "POST":
        id = request.POST.get("sid")
        student = Students.objects.get(pk = id)
        student.delete()
        return JsonResponse({"status": 1})
     else:
        return JsonResponse({"status": 0})

def update_student(request):
    if request.method == "POST":
        id = request.POST.get("sid")
        student = Students.objects.get(pk = id)

        student_data = {"id": student.id, "name":student.name, "email":student.email, "course":student.course}
                                         #to get the values returned and covert it to a list
        return JsonResponse(student_data)
    
#login 
def login_user(request):
    print(request.path)  # Logs the requested path
    print(request.method)  # Logs the request method
    if request.method == "POST":

        username = request.POST['userid']
        password = request.POST['password']
        user = authenticate(request, username = username , password = password)
        print("user", user)
        if user is not None:
            login(request, user)
       
            return redirect("views")
            #return render(request, 'index.html', locals())
        else:
            messages.warning(request, ("Username or Password is incorrect"))
            return redirect('login')
    else:
        return render(request, 'login.html', {})


#views
#this brings the html page
@login_required(login_url = 'login')
def views(request):
    return render(request, 'index.html')

#this brings the json response for ajax check script.js
@login_required(login_url = 'login')
def view_student(request):
    if request.method == "GET":
        try:
            student_val = Students.objects.values()  # Fetch all students as dictionaries
            student_data = list(student_val)        # Convert QuerySet to a list
            return JsonResponse({"status": 1, "student_data": student_data})
        except Exception as e:
            return JsonResponse({"status": 0, "error": str(e)})
    else:
    # If not a GET request, render the HTML template
     return render(request, "index.html", locals())

    
#Logout 
def logout_user(request):
    logout(request)
    messages.success(request, ("You  logged out"))
    return render(request, 'login.html', {})


  
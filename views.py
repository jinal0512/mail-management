from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib import messages,auth
from django.contrib.auth.models import User
from django.contrib.auth import logout
from django.core.mail import send_mail,EmailMessage
from django.conf import settings

def home(request):
    return render(request,'user/home.html')
# Create your views here.
def login(request):
    return render(request,'user/login.html')

def register(request):
    return render(request,'user/register.html')

def store(request):
    if request.method == "POST":
       fname     = request.POST["fname"]
       lname     = request.POST["lname"]
       email     = request.POST["email"]
       username  = request.POST["username"]
       mypassword  = request.POST["password"]
       myconfirm_password  = request.POST["confirm_password"]

       if mypassword == myconfirm_password:
            User.objects.create_user(first_name=fname,last_name=lname,email=email,username=username,password=mypassword);
            messages.success(request,"Registered Successfully");
            return redirect('/user/login') 
       else:
            messages.error(request,"Missmatch Password");
            return redirect('/user/register')
    else:
        return redirect('/user/register')


def login_check(request):
    myusername = request.POST["username"]
    mypassword = request.POST ["password"]

    result = auth.authenticate(username=myusername,password=mypassword)
    
    if result is None:
        messages.error (request,"Invalid username or password")
        return redirect('/user/login')
    else:
        auth.login(request,result)
        return redirect('/user/home')
        
def logout(request):
    auth.logout(request)
    return redirect('/user/login')

def email_sender(request):
    myto = request.POST["to"]
    mysubject = request.POST["subject"]
    mymessage = request.POST["message"]
    send_mail[mysubject,mymessage,settings.EMAIL_HOST_USER,[myto]]
    messages.success(request,"Email Sent Successfully..")
    return redirect('/user/home')
  
def email_sender(request):
    if request.method == 'POST':
        uploaded_file = request.FILES.get('attachment') 
        myto = request.POST.get("to")
        mysubject = request.POST.get("subject")
        mymessage = request.POST.get("message")

        if uploaded_file is None:
            return HttpResponse("No file uploaded", status=400)

        email = EmailMessage(
            subject=mysubject,
            body=mymessage,
            from_email=settings.EMAIL_HOST_USER,
            to=[myto]
        )
        email.attach(uploaded_file.name, uploaded_file.read(), uploaded_file.content_type)
        email.send()
        return HttpResponse("File received successfully")

    messages.success(request, "Email Sent Successfully.")
    return redirect('/user/home')

    # return render(request, 'home.html')

from django.shortcuts import render, redirect
from .models import Admin, Student, Login
from adminapp.models import *
from django.core.mail import send_mail
from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
import datetime

# Create your views here.

def index(request):
  try:
    return render(request, 'index.html')
  except:
    return redirect('mainapp:index')

def adlogin(request):
  try:
    if request.method == "POST":
      email = request.POST['email']
      password = request.POST['password']
      ad = Admin.objects.get(email = email)
      if ad and ad.password == password:
        request.session['admin'] = "Active"
        return redirect('adminapp:dash')
      else:
        return redirect('mainapp:adlogin')
    return render(request, 'adlogin.html')
  except:
    return redirect('mainapp:adlogin')

def logout(request):
  try:
    request.session.flush()
    return redirect('mainapp:index')
  except:
    return redirect('mainapp:index')

def reg(request):
  try:
    if request.method == "POST":
      name = request.POST['name']
      fname = request.POST['fname']
      mname = request.POST['mname']
      number = request.POST['number']
      email = request.POST['email']
      password = request.POST['password']
      gender = request.POST['gen']
      course = request.POST['course']
      branch = request.POST['branch']
      session = request.POST['session']
      address = request.POST['address']
      pic = request.FILES['pic']
      stu = Student()
      stu.name = name
      stu.fname = fname
      stu.mname = mname
      stu.number = number
      stu.email = email
      stu.gender = gender
      stu.course = course
      stu.branch = branch
      stu.session = session
      stu.address = address
      stu.pic = pic
      lo = Login.objects.create(email = email, password = password)
      stu.save()
      # Send Email After Successful Registration
      context = {
        'name': name,
        'email': email,
        'password': password,
        'year': datetime.datetime.now().year
      }
      html_content = render_to_string('email.html', context)
      subject = "Welcome to Biotech Park OLP"
      from_email = settings.EMAIL_HOST_USER
      to = [email]
      msg = EmailMultiAlternatives(subject, '', from_email, to)
      msg.attach_alternative(html_content, "text/html")
      msg.send()
      return redirect('mainapp:login')
    cr = Course.objects.all()
    br = Branch.objects.all()
    se = Session.objects.all()
    return render(request, 'reg.html', locals())
  except:
    return redirect('mainapp:reg')

def login(request):
  try:
    if request.method == "POST":
      email = request.POST['email']
      password = request.POST['password']
      lo = Login.objects.get(email = email)
      if lo and lo.password == password:
        student = Student.objects.get(email = email)
        request.session['student'] = student.id
        return redirect('studentapp:index')
      else:
        return redirect('mainapp:login')
    return render(request, 'login.html')
  except:
    return redirect('mainapp:login')

def service(request):
  return render(request, 'service.html')

def location(request):
  return render(request, 'location.html')

def certificate(request):
  return render(request, 'certificate.html')
from django.shortcuts import render, redirect
from .models import *
from mainapp.models import  Student, Login
from studentapp.models import Feedback

# Create your views here.

def index(request):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    stu = Student.objects.all()
    stul = len(stu)
    st = Study.objects.all()
    stl = len(st)
    n = News.objects.all()
    nl = len(n)
    fe = Feedback.objects.filter(feedtype = "Feedback")
    fel = len(fe)
    co = Feedback.objects.filter(feedtype = "Complain")
    col = len(co)
    su = Feedback.objects.filter(feedtype = "Suggestion")
    sul = len(su)
    return render(request, 'adminhome.html', locals())
  except:
    return redirect('mainapp:adlogin')

def adstudent(request):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    stu = Student.objects.all()
    return render(request, 'adstudent.html', locals())
  except:
    return redirect('mainapp:adlogin')

def delstudent(request, id):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    stu = Student.objects.filter(id = id)
    Login.objects.filter(email = stu.email).delete()
    stu.delete()
    return redirect('adminapp:adstudent')
  except:
    return redirect('mainapp:adlogin')
  
def adnews(request):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    if request.method == "POST":
      title = request.POST['title']
      desc = request.POST['desc']
      n = News.objects.create(title = title, desc = desc)
      # n.save()
      return redirect('adminapp:adnews')
    news = News.objects.all()
    return render(request, 'adnews.html', {'news': news})
  except:
    return redirect('mainapp:adlogin')
  
def addelnews(request, id):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    News.objects.filter(id = id).delete()
    return redirect('adminapp:adnews')
  except:
    return redirect('mainapp:adlogin')

def adbranch(request):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    if request.method == "POST":
      name = request.POST['name']
      br = Branch.objects.create(name = name)
      return redirect('adminapp:adbranch')
    br = Branch.objects.all()
    return render(request, 'adbranch.html', {'br': br})
  except:
    return redirect('mainapp:adlogin')

def adcourse(request):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    if request.method == "POST":
      name = request.POST['name']
      Course.objects.create(name = name)
      return redirect('adminapp:adcourse')
    br = Course.objects.all()
    return render(request, 'adcourse.html', {'br': br})
  except:
    return redirect('mainapp:adlogin')
  
def adsession(request):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    if request.method == "POST":
      name = request.POST['name']
      br = Session.objects.create(name = name)
      return redirect('adminapp:adsession')
    br = Session.objects.all()
    return render(request, 'adsession.html', {'br': br})
  except:
    return redirect('mainapp:adlogin')
  
def editbranch(request, id):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    if request.method == "POST":
      name = request.POST['name']
      Branch.objects.filter(id = id).update(name = name)
      return redirect('adminapp:adbranch')
    br = Branch.objects.all()
    b = Branch.objects.get(id = id)
    return render(request, 'adbranch.html', {'b': b, 'br': br})
  except:
    return redirect('mainapp:adlogin')
  
def editcourse(request, id):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    if request.method == "POST":
      name = request.POST['name']
      Course.objects.filter(id = id).update(name = name)
      return redirect('adminapp:adcourse')
    br = Course.objects.all()
    b = Course.objects.get(id = id)
    return render(request, 'adcourse.html', {'b': b, 'br': br})
  except:
    return redirect('mainapp:adlogin')
  
def editsession(request, id):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    if request.method == "POST":
      name = request.POST['name']
      Session.objects.filter(id = id).update(name = name)
      return redirect('adminapp:adsession')
    br = Session.objects.all()
    b = Session.objects.get(id = id)
    return render(request, 'adsession.html', {'b': b, 'br': br})
  except:
    return redirect('mainapp:adlogin')
  
def deletebranch(request, id):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    Branch.objects.filter(id = id).delete()
    return redirect('adminapp:adbranch')
  except:
    return redirect('mainapp:adlogin')

def deletecourse(request, id):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    Course.objects.filter(id = id).delete()
    return redirect('adminapp:adcourse')
  except:
    return redirect('mainapp:adlogin')

def deletesession(request, id):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    Session.objects.filter(id = id).delete()
    return redirect('adminapp:adsession')
  except:
    return redirect('mainapp:adlogin')

def adstudy(request):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    if request.method == "POST":
      course = request.POST['course']
      branch = request.POST['branch']
      session = request.POST['session']
      subject = request.POST['subject']
      file_name = request.POST['file_name']
      file = request.FILES['file']
      stu = Study()   # object create kia h class ka
      stu.course = course
      stu.branch = branch
      stu.session = session
      stu.subject = subject
      stu.file_name = file_name
      stu.file = file
      stu.save()
      return redirect('adminapp:adviewstudy')
    cr = Course.objects.all()
    br = Branch.objects.all()
    se = Session.objects.all()
    return render(request, 'adstudy.html', locals())
  except:
    return redirect('mainapp:adlogin')

def adviewstudy(request):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    st = Study.objects.all()
    return render(request, 'adviewstudy.html', locals())
  except:
    return redirect('mainapp:adlogin')

def adeditstudy(request, id):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    if request.method == "POST":
      course = request.POST['course']
      branch = request.POST['branch']
      session = request.POST['session']
      subject = request.POST['subject']
      file_name = request.POST['file_name']
      study = Study.objects.get(id = id)
      study.course = course
      study.branch = branch
      study.session = session
      study.subject = subject
      study.file_name = file_name
      try:
        if request.FILES['file']:
          study.file = request.FILES['file']
      except:
        pass
      study.save()
      return redirect('adminapp:adviewstudy')
    cr = Course.objects.all()
    br = Branch.objects.all()
    se = Session.objects.all()
    st = Study.objects.get(id = id)
    return render(request, 'adstudy.html', locals())
  except:
    return redirect('mainapp:adlogin')

def addeletestudy(request, id):
  try:
    if request.session['admin'] == None:
      return redirect('mainapp:adlogin')
    Study.objects.filter(id = id).delete()
    return redirect('adminapp:adviewstudy')
  except:
    return redirect('mainapp:adlogin')

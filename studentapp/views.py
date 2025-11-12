from django.shortcuts import render, redirect
from mainapp.models import Student
from adminapp.models import Study, News
from .models import Feedback

# Create your views here.

def index(request):
  try:
    if request.session['student'] == None:
      return redirect('mainap:login')
    else:
      stu = Student.objects.get(id = request.session['student'])
      st = Study.objects.filter(course = stu.course, branch = stu.branch, session = stu.session)
      stl = len(st)
      fe = Feedback.objects.filter(sid = stu.id, feedtype = "Feedback")
      fel = len(fe)
      co = Feedback.objects.filter(sid = stu.id, feedtype = "Complain")
      col = len(co)
      su = Feedback.objects.filter(sid = stu.id, feedtype = "Suggestion")
      sul = len(su)
      n = News.objects.all()
      nl = len(n)
      return render(request, 'studenthome.html', locals())
  except:
    return redirect('mainapp:login')

def ststudy(request):
  try:
    if request.session['student'] == None:
      return redirect('mainap:login')
    stid = request.session['student']
    stu = Student.objects.get(id = stid)
    st = Study.objects.filter(branch = stu.branch, session = stu.session, course = stu.course)
    return render(request, 'ststudy.html', locals())
  except:
    return redirect('mainapp:login')

def viewnews(request):
  try:
    if request.session['student'] == None:
      return redirect('mainap:login')
    news = News.objects.all()
    return render(request, 'stnews.html', locals())
  except:
    return redirect('mainapp:login')

def stfeed(request):
  try:
    if request.session['student'] == None:
      return redirect('mainap:login')
    if request.method == "POST":
      feedtype = request.POST['feedtype']
      title = request.POST['title']
      desc = request.POST['desc']
      sid = request.session['student']
      Feedback.objects.create(feedtype = feedtype, title = title, desc = desc, sid = sid)
      return redirect('studentapp:stfeed')
    return render(request, 'stfeed.html')
  except:
    return redirect('mainapp:login')

def viewstfeed(request):
  try:
    if request.session['student'] == None:
      return redirect('mainap:login')
    sid = request.session['student']
    feed = Feedback.objects.filter(sid = sid)
    return render(request, 'viewstfeed.html', locals())
  except:
    return redirect('mainapp:login')

def delfeed(request, id):
  try:
    if request.session['student'] == None:
      return redirect('mainap:login')
    Feedback.objects.filter(id = id).delete()
    return redirect('studentapp:viewstfeed')
  except:
    return redirect('mainapp:login')
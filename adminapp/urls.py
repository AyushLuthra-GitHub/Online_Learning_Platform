from django.urls import path
from . import views

urlpatterns = [
  path('', views.index, name = 'dash'),
  path('adnews/', views.adnews, name = 'adnews'),
  path('adstudent/', views.adstudent, name = 'adstudent'),
  path('delstudent/<id>', views.delstudent, name = 'delstudent'),
  path('adbranch/', views.adbranch, name = 'adbranch'),
  path('adcourse/', views.adcourse, name = 'adcourse'),
  path('adsession/', views.adsession, name = 'adsession'),
  path('editbranch/<id>', views.editbranch, name = 'editbranch'),
  path('editcourse/<id>', views.editcourse, name = 'editcourse'),
  path('editsession/<id>', views.editsession, name = 'editsession'),
  path('deletebranch/<id>', views.deletebranch, name = 'deletebranch'),
  path('deletecourse/<id>', views.deletecourse, name = 'deletecourse'),
  path('deletesession/<id>', views.deletesession, name = 'deletesession'),
  path('adstudy/', views.adstudy, name = 'adstudy'),
  path('adviewstudy/', views.adviewstudy, name = 'adviewstudy'),
  path('addeletestudy/<id>', views.addeletestudy, name = 'addeletestudy'),
  path('adeditstudy/<id>', views.adeditstudy, name = 'adeditstudy'),
  path('addelnews/<id>', views.addelnews, name = 'addelnews'),
]
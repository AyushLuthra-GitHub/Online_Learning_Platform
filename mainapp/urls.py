from django.urls import path
from . import views

urlpatterns = [
  path('', views.index, name = "index"),
  path('adminlogin', views.adlogin, name = "adlogin"),
  path('logout/', views.logout, name = "logout"),
  path('reg/', views.reg, name = "reg"),
  path('login/', views.login, name = "login"),
  path('service/', views.service, name = 'service'),
  path('location/', views.location, name = 'location'),
  path('certificate/', views.certificate, name = 'certificate'),
]
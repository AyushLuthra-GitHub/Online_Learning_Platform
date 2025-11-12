from django.contrib import admin
from .models import *

# Register your models here.

admin.site.register(News)
admin.site.register(Branch)
admin.site.register(Course)
admin.site.register(Session)
admin.site.register(Study)
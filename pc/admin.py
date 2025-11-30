from django.contrib import admin
from .models import Brand,Laptop,Stock

# Register your models here.

admin.site.register(Brand)
admin.site.register(Laptop)
admin.site.register(Stock)
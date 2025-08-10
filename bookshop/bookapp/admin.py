from django.contrib import admin
from .models import Book, UserProfile, Staff, Shop

# Registrace modelů pro Django admin
admin.site.register(Book)
admin.site.register(UserProfile)
admin.site.register(Staff)
admin.site.register(Shop)

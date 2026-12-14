"""Django 后台注册。"""
from django.contrib import admin
from .models import User, Asset, BorrowRecord

admin.site.register(User)
admin.site.register(Asset)
admin.site.register(BorrowRecord)

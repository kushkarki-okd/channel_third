from django.contrib import admin
from .models import chat,Group
# Register your models here.

@admin.register(chat)
class ChatModelAdmin(admin.ModelAdmin):
    list_display=['id','content','time','group']

@admin.register(Group)
class GroupModelAdmin(admin.ModelAdmin):
    list_display=['id','name']
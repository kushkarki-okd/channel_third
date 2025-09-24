from django.db import models
from django.contrib.auth.models import User

class chat(models.Model):
    content= models.CharField(max_length=200)
    time=models.DateTimeField(auto_now=True)
    group=models.ForeignKey('Group',on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True, blank=True)

    def __str__(self):
      username = self.user.username if self.user else "Anonymous"
      return f"{username}: {self.content}"



class Group(models.Model):
    name=models.CharField(max_length=20)  
    def __str__(self):
       return self.name  

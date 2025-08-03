from django.db import models
from django.contrib.auth.models import User

class LostItem(models.Model):
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='lost_items', null=True, blank=True)

    title = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=100)
    date_lost = models.DateField(auto_now_add=True)
    image = models.ImageField(upload_to='lost_items/')
    is_returned = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class FoundItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='found_items', null=True, blank=True)

    title = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=100)
    date_found = models.DateField(auto_now_add=True)
    image = models.ImageField(upload_to='found_items/')
    is_returned = models.BooleanField(default=False)

    def __str__(self):
        return self.title

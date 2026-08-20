from django.db import models
from django.contrib.auth.models import User

# Creating template 
class Blog(models.Model):
    # Int properties or keys to sending data in database
    title = models.CharField(max_length=200)
    # subtitle = models.CharField(max_length=100)
    description = models.TextField()

    # Declearation and creation base for this modal
    def __str__(self):
        # returning output from base prop title
        return self.title

# Agent = (LIST = Apple, Banan, Grapes)

class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    phone = models.CharField(max_length=15, blank=True)

    bio = models.TextField(blank=True)

    def __str__(self):
        return self.user.username



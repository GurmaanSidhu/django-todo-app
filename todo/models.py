from django.db import models

# Create your models here.

class Task(models.Model):  # create database table
    title = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)

    def __str__(self): # Controls how the object appears in admin panel.
        return self.title
    

    # python manage.py makemigrations
    # python manage.py migrate
    # This actually creates the table in SQLite database. Django just generated SQL behind the scenes.


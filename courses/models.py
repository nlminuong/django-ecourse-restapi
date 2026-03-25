from django.db import models

from django.contrib.auth.models import AbstractUser
class User(AbstractUser):
    avatar = models.ImageField(upload_to='users/%Y%m', null=True, blank=True)
# Create your models here.

class BaseModel(models.Model):
    active = models.BooleanField(default=True)
    created_date = models.DateTimeField(auto_now_add=True, null=True)
    updated_date = models.DateTimeField(auto_now=True, null=True)
    class Meta:
        abstract = True


class Category(BaseModel):
    name = models.CharField(max_length=50, unique = True)
    def __str__(self):
        return self.name

class Course(BaseModel):
    subject = models.CharField(max_length=255)
    description = models.TextField(null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE,related_name='courses')
    image = models.ImageField(upload_to='courses/%Y%m', null=True, blank=True)


    def __str__(self):
        return self.subject

class Lesson(BaseModel):
    subject = models.CharField(max_length=255)
    content = models.TextField(null=True)
    image = models.ImageField(upload_to='lessons/%Y%m', null=True)
    course = models.ForeignKey(Course, on_delete=models.PROTECT)
    tags = models.ManyToManyField('Tag')
    def __str__(self):
        return self.subject



class Tag(BaseModel):
    name = models.CharField(max_length=255, unique=True)
    def __str__(self):
        return self.name


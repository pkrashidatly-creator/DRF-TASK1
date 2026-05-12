from django.db import models


# class Book(models.Model):
#     title = models.CharField(max_length=100)
#     price = models.IntegerField()

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()   


    def __str__(self):
        return self.name


# class Student1(models.Model):
#     name = models.CharField(max_length=100)
#     image = models.ImageField(upload_to='students/')
# # Create your models here.
# class student(models.Model):
#     name = models.CharField(max_length=100)
#     age=models.IntegerField()

#     def __str__(self):
#         return self.name
# class Author(models.Model):
#     name = models.CharField(max_length=100)

#     def __str__(self):
#         return self.name
# class book(models.Model):
#     title = models.CharField(max_length=100)
#     author = models.ForeignKey(Author,on_delete=models.CASCADE)
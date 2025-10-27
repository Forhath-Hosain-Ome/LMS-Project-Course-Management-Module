from django.db import models
from django.urls import reverse
from django.contrib.auth import get_user_model


User = get_user_model()


class Category(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        ordering = ['name']


    def __str__(self):
        return self.name


    def get_absolute_url(self):
        return reverse('courses:category-detail', args=[self.pk])


    class Instructor(models.Model):
        # You can link to the project's User model instead if you prefer
        user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='instructor_profile')
        bio = models.TextField(blank=True)


    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username}"


class Course(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='courses')
    instructors = models.ManyToManyField(Instructor, related_name='courses')
    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        ordering = ['-created_at']


    def __str__(self):
        return self.title


    def get_absolute_url(self):
        return reverse('courses:course-detail', args=[self.pk])
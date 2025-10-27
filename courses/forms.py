from django import forms
from .models import Category, Course


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'description', 'category', 'instructors']
        widgets = {
        'instructors': forms.CheckboxSelectMultiple,
        'description': forms.Textarea(attrs={'rows': 4}),
        }
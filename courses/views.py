from django.shortcuts import get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.decorators import user_passes_test
from django.utils.decorators import method_decorator
from .models import Category, Course
from .forms import CategoryForm, CourseForm


# Decorator to restrict access to staff users (admins). Change to is_superuser if needed.
def admin_required(user):
    return user.is_active and user.is_staff


admin_decorator = [method_decorator(user_passes_test(admin_required))]


# CATEGORY VIEWS
@method_decorator(user_passes_test(admin_required), name='dispatch')
class CategoryListView(ListView):
    model = Category
    template_name = 'courses/category_list.html'
    context_object_name = 'categories'
    paginate_by = 20


@method_decorator(user_passes_test(admin_required), name='dispatch')
class CategoryDetailView(DetailView):
    model = Category
    template_name = 'courses/category_detail.html'


@method_decorator(user_passes_test(admin_required), name='dispatch')
class CategoryCreateView(CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'courses/category_form.html'


@method_decorator(user_passes_test(admin_required), name='dispatch')
class CategoryUpdateView(UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'courses/category_form.html'


@method_decorator(user_passes_test(admin_required), name='dispatch')
class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'courses/category_confirm_delete.html'
    success_url = reverse_lazy('courses:category-list')


# COURSE VIEWS
@method_decorator(user_passes_test(admin_required), name='dispatch')
class CourseListView(ListView):
    model = Course
    template_name = 'courses/course_list.html'
    context_object_name = 'courses'
    success_url = reverse_lazy('courses:course-list')
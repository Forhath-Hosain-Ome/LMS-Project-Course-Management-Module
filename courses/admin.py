from django.contrib import admin
from .models import Category, Instructor, Course


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description')
    search_fields = ('name',)


@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ('id', 'user',)
    search_fields = ('user__username', 'user__first_name', 'user__last_name')


class InstructorInline(admin.TabularInline):
    model = Course.instructors.through
    extra = 1


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category', 'instructor_list')
    search_fields = ('title', 'description', 'category__name')
    list_filter = ('category',)
    inlines = [InstructorInline]
    exclude = ('instructors',)


    def instructor_list(self, obj):
        return ", ".join(str(i) for i in obj.instructors.all())
    instructor_list.short_description = 'Instructors'
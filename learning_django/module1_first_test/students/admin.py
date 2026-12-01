from django.contrib import admin
from .models import Student

class StudentAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'age', 'graduation_year']

# Register your models here.
admin.site.register(Student, StudentAdmin)

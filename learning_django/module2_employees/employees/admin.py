from django.contrib import admin
from django.db.models import Value
from django.db.models.functions import Concat
from .models import Department, Employee

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['id', 'full_name', 'designation', 'start_date', 'is_active']
    list_filter = ['manager']
    list_editable = ['is_active']
    list_display_links = ['full_name']
    ordering = ['-id']

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(
            full_name_search = Concat('first_name', Value(' '), 'last_name')
        )

    search_fields = ['full_name_search', 'email']

admin.site.register(Employee, EmployeeAdmin)
admin.site.register(Department)
from django.contrib import admin
from .models import Employee, Attendance, Department


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):

    list_display = (
        'employee_id',
        'name',
        'email',
        'department',
        'salary',
        'status',
    )

    search_fields = (
        'name',
        'employee_id',
        'email',
    )

    list_filter = (
        'department',
        'status',
    )


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    list_display = (
        'employee',
        'date',
        'status',
    )

    search_fields = (
        'employee__name',
    )

    list_filter = (
        'status',
        'date',
    )


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'head',
    )

    search_fields = (
        'name',
        'head',
    )
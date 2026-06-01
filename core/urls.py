from django.urls import path
from .views import dashboard, employee_list, add_employee, delete_employee, edit_employee, employee_detail, attendance, mark_attendance, departments, add_department, edit_department, delete_department, reports, export_employees_csv, export_employees_pdf

urlpatterns = [
    path('', dashboard, name='dashboard'),

    path('employees/', employee_list, name='employee_list'),

    path('add-employee/', add_employee, name='add_employee'),

    path('delete-employee/<int:id>/', delete_employee, name='delete_employee'),

    path('edit-employee/<int:id>/', edit_employee, name='edit_employee'),

    path('employee/<int:employee_id>/', employee_detail, name='employee_detail'),

    path('attendance/', attendance, name='attendance'),

    path('attendance/<int:employee_id>/<str:status>/',  mark_attendance, name='mark_attendance'),

    path('departments/', departments, name='departments'),

    path('reports/', reports, name='reports'),

    path('export-employees-csv/', export_employees_csv, name='export_employees_csv'),

    path('export-employees-pdf/', export_employees_pdf, name='export_employees_pdf'),

    path('edit-department/<int:department_id>/', edit_department, name='edit_department'),

    path('delete-department/<int:department_id>/', delete_department, name='delete_department'),

    path('add-department/', add_department, name='add_department'),


]
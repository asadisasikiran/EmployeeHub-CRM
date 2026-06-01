from .models import Employee, Attendance, Department            
from datetime import date
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Employee
from django.db.models import Q

import csv
from reportlab.platypus import SimpleDocTemplate, Table


@login_required
def dashboard(request):

    employees = Employee.objects.all()

    total_employees = employees.count()

    active_employees = employees.filter(
        status='Active'
    ).count()

    inactive_employees = employees.filter(
        status='Inactive'
    ).count()

    recent_employees = Employee.objects.all().order_by(
        '-created_at'
    )[:5]

    department_labels = []

    department_counts = []

    for department in Department.objects.all():

        department_labels.append(
            department.name
        )

        department_counts.append(

            Employee.objects.filter(
                department=department.name
            ).count()

        )

    present_today = Attendance.objects.filter(
        status='Present'
    ).count()

    absent_today = Attendance.objects.filter(
        status='Absent'
    ).count()

    departments_count = Department.objects.count()

    department_data = Department.objects.all()

    context = {

        'employees': employees,

        'total_employees': total_employees,

        'active_employees': active_employees,

        'inactive_employees': inactive_employees,

        'recent_employees': recent_employees,

        'department_labels': department_labels,

        'department_counts': department_counts,

        'departments_count': departments_count,

        'present_today': present_today,

        'absent_today': absent_today,

        'department_data': department_data,

    }

    return render(request, 'dashboard.html', context)


@login_required
def employee_list(request):

    search_query = request.GET.get('search')

    employees = Employee.objects.all().order_by(
        '-created_at'
    )

    if search_query:

        employees = employees.filter(

            Q(name__icontains=search_query) |

            Q(employee_id__icontains=search_query) |

            Q(email__icontains=search_query)

        )

    page = request.GET.get('page')

    paginator = Paginator(
        employees,
        5
    )

    employees = paginator.get_page(
        page
    )

    context = {
        'employees': employees
    }

    return render(request, 'employee_list.html', context)

@login_required
def add_employee(request):

    if request.method == 'POST':

        employee_id = request.POST.get('employee_id')
        name = request.POST.get('name')
        email = request.POST.get('email')
        department = request.POST.get('department')
        salary = request.POST.get('salary')
        status = request.POST.get('status')
        profile_image = request.FILES.get('profile_image')

        Employee.objects.create(
            employee_id=employee_id,
            name=name,
            email=email,
            department=department,
            salary=salary,
            status=status,
            profile_image=profile_image
        )

        return redirect('employee_list')

    departments = Department.objects.all()

    return render(
        request,
        'add_employee.html',
        {
            'departments': departments
        }
    )

@login_required
def delete_employee(request, id):

    employee = Employee.objects.get(id=id)

    employee.delete()

    return redirect('employee_list')

@login_required
def edit_employee(request, id):

    employee = Employee.objects.get(id=id)

    if request.method == 'POST':

        employee.employee_id = request.POST.get('employee_id')

        employee.name = request.POST.get('name')

        employee.email = request.POST.get('email')

        employee.department = request.POST.get('department')

        employee.salary = request.POST.get('salary')

        employee.status = request.POST.get('status')

        if request.FILES.get('profile_image'):

            employee.profile_image = request.FILES.get(
                'profile_image'
            )

        employee.save()

        return redirect('employee_list')

    context = {
        'employee': employee,
        'departments': Department.objects.all()
    }

    return render(request, 'edit_employee.html', context)

@login_required
def employee_detail(request, employee_id):

    employee = get_object_or_404(
        Employee,
        id=employee_id
    )

    context = {

        'employee': employee

    }

    return render(
        request,
        'employee_detail.html',
        context
    )

@login_required
def attendance(request):

    employees = Employee.objects.all()

    filter_status = request.GET.get(
        'status'
    )

    if filter_status:

        attendance_employee_ids = Attendance.objects.filter(
            status=filter_status
        ).values_list(
            'employee_id',
            flat=True
        )

        employees = employees.filter(
            id__in=attendance_employee_ids
        )

    attendance_dict = {}

    for employee in employees:
        attendance = Attendance.objects.filter(
            employee=employee
        ).first()

        if attendance:
            attendance_dict[employee.id] = attendance.status

    context = {
        'employees': employees,
        'attendance_dict': attendance_dict
    }

    return render(
        request,
        'attendance.html',
        context
    )


@login_required
def reports(request):

    total_employees = Employee.objects.count()

    active_employees = Employee.objects.filter(
        status='Active'
    ).count()

    inactive_employees = Employee.objects.filter(
        status='Inactive'
    ).count()

    departments_count = Department.objects.count()

    department_data = Department.objects.all()

    employee_data = Employee.objects.all()

    attendance_data = Attendance.objects.all()

    context = {

        'total_employees': total_employees,

        'active_employees': active_employees,

        'inactive_employees': inactive_employees,

        'departments_count': departments_count,

        'department_data': department_data,

        'employee_data': employee_data,

        'attendance_data': attendance_data,

    }

    return render(
        request,
        'reports.html',
        context
    )


@login_required
def mark_attendance(request, employee_id, status):

    employee = get_object_or_404(
        Employee,
        id=employee_id
    )

    attendance, created = Attendance.objects.get_or_create(
        employee=employee,
        date=date.today(),
        defaults={
            'status': status
        }
    )

    if not created:
        attendance.status = status
        attendance.save()

    return redirect('attendance')

@login_required
def departments(request):

    departments = Department.objects.all()

    context = {
        'departments': departments
    }

    return render(
        request,
        'departments.html',
        context
    )


@login_required
def add_department(request):

    if request.method == 'POST':

        name = request.POST.get('name')

        head = request.POST.get('head')

        Department.objects.create(
            name=name,
            head=head
        )

        return redirect(
            'departments'
        )

    return render(
        request,
        'add_department.html'
    )


@login_required
def edit_department(request, department_id):

    department = Department.objects.get(
        id=department_id
    )

    if request.method == 'POST':

        department.name = request.POST.get(
            'name'
        )

        department.head = request.POST.get(
            'head'
        )

        department.save()

        return redirect(
            'departments'
        )

    context = {

        'department': department

    }

    return render(
        request,
        'edit_department.html',
        context
    )


@login_required
def delete_department(request, department_id):

    department = Department.objects.get(
        id=department_id
    )

    department.delete()

    return redirect(
        'departments'
    )


@login_required
def export_employees_csv(request):

    response = HttpResponse(
        content_type='text/csv'
    )

    response[
        'Content-Disposition'
    ] = 'attachment; filename="employees_report.csv"'

    writer = csv.writer(response)

    writer.writerow([
        'Employee ID',
        'Name',
        'Email',
        'Department',
        'Status'
    ])

    employees = Employee.objects.all()

    for employee in employees:

        writer.writerow([
            employee.employee_id,
            employee.name,
            employee.email,
            employee.department,
            employee.status
        ])

    return response


@login_required
def export_employees_pdf(request):

    response = HttpResponse(
        content_type='application/pdf'
    )

    response[
        'Content-Disposition'
    ] = 'attachment; filename="employees_report.pdf"'

    pdf = SimpleDocTemplate(response)

    data = [
        [
            'Employee ID',
            'Name',
            'Department',
            'Status'
        ]
    ]

    employees = Employee.objects.all()

    for employee in employees:

        data.append([
            employee.employee_id,
            employee.name,
            employee.department,
            employee.status
        ])

    table = Table(data)

    pdf.build([table])

    return response
from django.db import models


class Employee(models.Model):

    department_choices = [
        ('HR', 'HR'),
        ('IT', 'IT'),
        ('Finance', 'Finance'),
        ('Sales', 'Sales'),
    ]

    status_choices = [
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    ]

    employee_id = models.CharField(max_length=20, unique=True)

    name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=15)

    department = models.CharField(
        max_length=50,
        choices=department_choices
    )

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    status = models.CharField(
        max_length=20,
        choices=status_choices,
        default='Active'
    )

    profile_image = models.ImageField(
        upload_to='employees/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Department(models.Model):

    name = models.CharField(
        max_length=100
    )

    head = models.CharField(
        max_length=100
    )

    def __str__(self):
        return self.name
    

class Attendance(models.Model):

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )

    date = models.DateField()

    status = models.CharField(
        max_length=10,
        choices=[
            ('Present', 'Present'),
            ('Absent', 'Absent')
        ]
    )

    class Meta:

        unique_together = (
            'employee',
            'date'
        )

    def __str__(self):
        return f"{self.employee.name} - {self.date}"
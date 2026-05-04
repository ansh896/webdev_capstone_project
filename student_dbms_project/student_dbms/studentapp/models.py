from django.db import models

DEPARTMENT_CHOICES = [
    ('CSE', 'Computer Science'),
    ('ECE', 'Electronics & Communication'),
    ('ME', 'Mechanical Engineering'),
    ('CE', 'Civil Engineering'),
    ('EE', 'Electrical Engineering'),
    ('IT', 'Information Technology'),
]

GENDER_CHOICES = [
    ('M', 'Male'),
    ('F', 'Female'),
    ('O', 'Other'),
]

class Department(models.Model):
    code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    hod = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class Student(models.Model):
    roll_no = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='students')
    year = models.IntegerField(choices=[(1,'1st Year'),(2,'2nd Year'),(3,'3rd Year'),(4,'4th Year')])
    cgpa = models.DecimalField(max_digits=4, decimal_places=2, default=0.00)
    address = models.TextField(blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    admission_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.roll_no} - {self.name}"

    class Meta:
        ordering = ['roll_no']


class Course(models.Model):
    code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='courses')
    credits = models.IntegerField(default=3)
    semester = models.IntegerField()

    def __str__(self):
        return f"{self.code} - {self.name}"

    class Meta:
        ordering = ['code']


class Grade(models.Model):
    GRADE_CHOICES = [
        ('O', 'Outstanding (10)'),
        ('A+', 'Excellent (9)'),
        ('A', 'Very Good (8)'),
        ('B+', 'Good (7)'),
        ('B', 'Above Average (6)'),
        ('C', 'Average (5)'),
        ('F', 'Fail (0)'),
    ]
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='grades')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='grades')
    grade = models.CharField(max_length=2, choices=GRADE_CHOICES)
    semester = models.IntegerField()
    year = models.IntegerField()

    class Meta:
        unique_together = ('student', 'course')

    def __str__(self):
        return f"{self.student.name} - {self.course.code}: {self.grade}"

from django.core.management.base import BaseCommand
from studentapp.models import Department, Student, Course
from decimal import Decimal
import random

class Command(BaseCommand):
    help = 'Seed the database with sample data'

    def handle(self, *args, **kwargs):
        self.stdout.write('🌱 Seeding database...')

        # Departments
        depts_data = [
            ('CSE', 'Computer Science', 'Dr. Ramesh Kumar'),
            ('ECE', 'Electronics & Communication', 'Dr. Priya Singh'),
            ('ME',  'Mechanical Engineering', 'Dr. Anil Sharma'),
            ('CE',  'Civil Engineering', 'Dr. Sunita Verma'),
            ('IT',  'Information Technology', 'Dr. Rahul Gupta'),
        ]
        depts = {}
        for code, name, hod in depts_data:
            d, _ = Department.objects.get_or_create(code=code, defaults={'name': name, 'hod': hod})
            depts[code] = d

        # Students
        students_data = [
            ('CSE2024001', 'Arjun Mehta',   'arjun@college.edu',   '+91-9876543210', 'M', 'CSE', 2, Decimal('8.75')),
            ('CSE2024002', 'Priya Sharma',   'priya@college.edu',   '+91-9876543211', 'F', 'CSE', 2, Decimal('9.20')),
            ('ECE2023001', 'Rohan Verma',    'rohan@college.edu',   '+91-9876543212', 'M', 'ECE', 3, Decimal('7.50')),
            ('ME2022001',  'Ananya Singh',   'ananya@college.edu',  '+91-9876543213', 'F', 'ME',  4, Decimal('8.10')),
            ('IT2024001',  'Vikram Patel',   'vikram@college.edu',  '+91-9876543214', 'M', 'IT',  2, Decimal('6.80')),
            ('CE2023001',  'Neha Gupta',     'neha@college.edu',    '+91-9876543215', 'F', 'CE',  3, Decimal('7.90')),
            ('CSE2023001', 'Aditya Kumar',   'aditya@college.edu',  '+91-9876543216', 'M', 'CSE', 3, Decimal('8.50')),
            ('ECE2024001', 'Riya Desai',     'riya@college.edu',    '+91-9876543217', 'F', 'ECE', 1, Decimal('9.00')),
        ]

        for roll, name, email, phone, gender, dept_code, year, cgpa in students_data:
            Student.objects.get_or_create(
                roll_no=roll,
                defaults={
                    'name': name, 'email': email, 'phone': phone,
                    'gender': gender, 'department': depts[dept_code],
                    'year': year, 'cgpa': cgpa,
                }
            )

        # Courses
        courses_data = [
            ('CS101', 'Data Structures', 'CSE', 4, 2),
            ('CS201', 'Database Systems', 'CSE', 4, 3),
            ('CS301', 'Operating Systems', 'CSE', 4, 4),
            ('EC101', 'Digital Electronics', 'ECE', 4, 2),
            ('IT101', 'Web Technologies', 'IT', 3, 3),
        ]
        for code, name, dept_code, credits, sem in courses_data:
            Course.objects.get_or_create(
                code=code,
                defaults={'name': name, 'department': depts[dept_code], 'credits': credits, 'semester': sem}
            )

        self.stdout.write(self.style.SUCCESS('✅ Sample data seeded successfully!'))
        self.stdout.write(f'   Departments: {Department.objects.count()}')
        self.stdout.write(f'   Students: {Student.objects.count()}')
        self.stdout.write(f'   Courses: {Course.objects.count()}')

from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.db.models import Q, Count, Avg
from django.contrib import messages
from .models import Student, Department, Course, Grade
import json


def dashboard(request):
    total_students = Student.objects.filter(is_active=True).count()
    total_departments = Department.objects.count()
    total_courses = Course.objects.count()
    avg_cgpa = Student.objects.filter(is_active=True).aggregate(avg=Avg('cgpa'))['avg'] or 0

    dept_stats = Department.objects.annotate(student_count=Count('students')).values(
        'name', 'student_count'
    )
    year_stats = Student.objects.filter(is_active=True).values('year').annotate(count=Count('id'))
    recent_students = Student.objects.filter(is_active=True).order_by('-admission_date')[:5]

    context = {
        'total_students': total_students,
        'total_departments': total_departments,
        'total_courses': total_courses,
        'avg_cgpa': round(avg_cgpa, 2),
        'dept_stats': list(dept_stats),
        'year_stats': list(year_stats),
        'recent_students': recent_students,
    }
    return render(request, 'studentapp/dashboard.html', context)


# ── STUDENT VIEWS ──────────────────────────────────────────────────────────────

def student_list(request):
    query = request.GET.get('q', '')
    dept_filter = request.GET.get('dept', '')
    year_filter = request.GET.get('year', '')

    students = Student.objects.select_related('department').filter(is_active=True)
    if query:
        students = students.filter(
            Q(name__icontains=query) | Q(roll_no__icontains=query) | Q(email__icontains=query)
        )
    if dept_filter:
        students = students.filter(department__id=dept_filter)
    if year_filter:
        students = students.filter(year=year_filter)

    departments = Department.objects.all()
    context = {'students': students, 'departments': departments,
                'query': query, 'dept_filter': dept_filter, 'year_filter': year_filter}
    return render(request, 'studentapp/student_list.html', context)


def student_add(request):
    departments = Department.objects.all()
    if request.method == 'POST':
        try:
            dept = Department.objects.get(id=request.POST['department'])
            Student.objects.create(
                roll_no=request.POST['roll_no'],
                name=request.POST['name'],
                email=request.POST['email'],
                phone=request.POST['phone'],
                gender=request.POST['gender'],
                department=dept,
                year=request.POST['year'],
                cgpa=request.POST.get('cgpa', 0),
                address=request.POST.get('address', ''),
                date_of_birth=request.POST.get('date_of_birth') or None,
            )
            messages.success(request, f"Student added successfully!")
            return redirect('student_list')
        except Exception as e:
            messages.error(request, f"Error: {e}")
    return render(request, 'studentapp/student_form.html', {'departments': departments, 'action': 'Add'})


def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    departments = Department.objects.all()
    if request.method == 'POST':
        try:
            student.roll_no = request.POST['roll_no']
            student.name = request.POST['name']
            student.email = request.POST['email']
            student.phone = request.POST['phone']
            student.gender = request.POST['gender']
            student.department = Department.objects.get(id=request.POST['department'])
            student.year = request.POST['year']
            student.cgpa = request.POST.get('cgpa', 0)
            student.address = request.POST.get('address', '')
            student.date_of_birth = request.POST.get('date_of_birth') or None
            student.save()
            messages.success(request, "Student updated successfully!")
            return redirect('student_list')
        except Exception as e:
            messages.error(request, f"Error: {e}")
    return render(request, 'studentapp/student_form.html',
                  {'student': student, 'departments': departments, 'action': 'Edit'})


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.is_active = False
        student.save()
        messages.success(request, f"Student {student.name} deleted.")
        return redirect('student_list')
    return render(request, 'studentapp/confirm_delete.html', {'object': student, 'type': 'Student'})


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    grades = Grade.objects.filter(student=student).select_related('course')
    return render(request, 'studentapp/student_detail.html', {'student': student, 'grades': grades})


# ── DEPARTMENT VIEWS ───────────────────────────────────────────────────────────

def dept_list(request):
    departments = Department.objects.annotate(student_count=Count('students'))
    return render(request, 'studentapp/dept_list.html', {'departments': departments})


def dept_add(request):
    if request.method == 'POST':
        try:
            Department.objects.create(
                code=request.POST['code'],
                name=request.POST['name'],
                hod=request.POST.get('hod', ''),
            )
            messages.success(request, "Department added!")
            return redirect('dept_list')
        except Exception as e:
            messages.error(request, f"Error: {e}")
    return render(request, 'studentapp/dept_form.html', {'action': 'Add'})


def dept_edit(request, pk):
    dept = get_object_or_404(Department, pk=pk)
    if request.method == 'POST':
        try:
            dept.code = request.POST['code']
            dept.name = request.POST['name']
            dept.hod = request.POST.get('hod', '')
            dept.save()
            messages.success(request, "Department updated!")
            return redirect('dept_list')
        except Exception as e:
            messages.error(request, f"Error: {e}")
    return render(request, 'studentapp/dept_form.html', {'dept': dept, 'action': 'Edit'})


def dept_delete(request, pk):
    dept = get_object_or_404(Department, pk=pk)
    if request.method == 'POST':
        dept.delete()
        messages.success(request, "Department deleted.")
        return redirect('dept_list')
    return render(request, 'studentapp/confirm_delete.html', {'object': dept, 'type': 'Department'})


# ── API ENDPOINT ───────────────────────────────────────────────────────────────

def api_stats(request):
    data = {
        'dept_labels': [],
        'dept_counts': [],
        'year_labels': [],
        'year_counts': [],
    }
    for d in Department.objects.annotate(c=Count('students')):
        data['dept_labels'].append(d.name)
        data['dept_counts'].append(d.c)
    year_map = {1: '1st Year', 2: '2nd Year', 3: '3rd Year', 4: '4th Year'}
    for y in Student.objects.filter(is_active=True).values('year').annotate(c=Count('id')).order_by('year'):
        data['year_labels'].append(year_map.get(y['year'], str(y['year'])))
        data['year_counts'].append(y['c'])
    return JsonResponse(data)

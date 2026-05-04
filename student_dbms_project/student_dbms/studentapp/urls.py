from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    # Students
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.student_add, name='student_add'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('students/<int:pk>/edit/', views.student_edit, name='student_edit'),
    path('students/<int:pk>/delete/', views.student_delete, name='student_delete'),

    # Departments
    path('departments/', views.dept_list, name='dept_list'),
    path('departments/add/', views.dept_add, name='dept_add'),
    path('departments/<int:pk>/edit/', views.dept_edit, name='dept_edit'),
    path('departments/<int:pk>/delete/', views.dept_delete, name='dept_delete'),

    # API
    path('api/stats/', views.api_stats, name='api_stats'),
]

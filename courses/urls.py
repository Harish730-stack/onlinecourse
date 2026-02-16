from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    path('add-course/', views.add_course, name='add_course'),
    path('course/<int:id>/', views.course_detail, name='course_detail'),
    path('enroll/<int:id>/', views.enroll, name='enroll'),
    path('complete/<int:id>/', views.complete_course, name='complete'),
    path('rate/<int:id>/', views.rate_course, name='rate'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
    path('instructor-dashboard/', views.instructor_dashboard, name='instructor_dashboard'),
    path('pay/<int:id>/', views.pay_course, name='pay'),


]

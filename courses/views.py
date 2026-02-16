from django.shortcuts import render, redirect, get_object_or_404
from .models import Course, Enrollment, Rating, Profile
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# HOME + SEARCH
def home(request):
    query = request.GET.get('q')
    if query:
        courses = Course.objects.filter(title__icontains=query)
    else:
        courses = Course.objects.all()

    return render(request, 'home.html', {'courses': courses})


# REGISTER
def register(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        role = request.POST['role']

        user = User.objects.create_user(username=username, password=password)
        Profile.objects.create(user=user, role=role)

        return redirect('login')

    return render(request, 'register.html')


# LOGIN
def user_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')

    return render(request, 'login.html')


# LOGOUT
def user_logout(request):
    logout(request)
    return redirect('home')


# ADD COURSE (INSTRUCTOR ONLY)
@login_required
def add_course(request):
    profile = Profile.objects.filter(user=request.user).first()

    if not profile or profile.role != "instructor":
        return redirect('home')

    if request.method == "POST":
        Course.objects.create(
            instructor=request.user,
            title=request.POST['title'],
            description=request.POST['description'],
            video_url=request.POST['video_url'],
            price=request.POST['price']
        )
        return redirect('home')

    return render(request, 'add_course.html')


# COURSE DETAIL
@login_required
def course_detail(request, id):
    course = get_object_or_404(Course, id=id)
    enrollment = Enrollment.objects.filter(user=request.user, course=course).first()

    return render(request, 'course_detail.html', {
        'course': course,
        'enrolled': enrollment
    })


# ENROLL COURSE
@login_required
def enroll(request, id):
    course = get_object_or_404(Course, id=id)

    already_enrolled = Enrollment.objects.filter(user=request.user, course=course).exists()
    if not already_enrolled:
        Enrollment.objects.create(user=request.user, course=course)

    return redirect('course_detail', id=id)


# PAYMENT (SIMULATION)
@login_required
def pay_course(request, id):
    enrollment = get_object_or_404(Enrollment, user=request.user, course_id=id)
    enrollment.paid = True
    enrollment.save()

    return redirect('course_detail', id=id)


# MARK COURSE COMPLETE + UPDATE PROGRESS
@login_required
def complete_course(request, id):
    enrollment = get_object_or_404(Enrollment, user=request.user, course_id=id)
    enrollment.progress = 100
    enrollment.completed = True
    enrollment.save()

    return redirect('student_dashboard')


# RATE COURSE
@login_required
def rate_course(request, id):
    if request.method == "POST":
        Rating.objects.create(
            user=request.user,
            course_id=id,
            stars=request.POST['stars'],
            review=request.POST['review']
        )

    return redirect('course_detail', id=id)


# STUDENT DASHBOARD
@login_required
def student_dashboard(request):
    enrollments = Enrollment.objects.filter(user=request.user)
    return render(request, 'student_dashboard.html', {'enrollments': enrollments})


# INSTRUCTOR DASHBOARD
@login_required
def instructor_dashboard(request):
    courses = Course.objects.filter(instructor=request.user)
    return render(request, 'instructor_dashboard.html', {'courses': courses})

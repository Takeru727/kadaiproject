from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('student/add/', views.student_add, name='student_add'),
    path('score/add/', views.score_add, name='score_add'),
    path('score/student/<int:student_id>/', views.score_student, name='score_student'),
    path('score/subject/<int:subject_id>/', views.score_subject, name='score_subject'),
    path('contact/', views.contact, name='contact'),
]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('mahasiswa/', views.mahasiswa_dashboard, name='mahasiswa_dashboard'),
    path('admin/', views.admin_dashboard, name='admin_dashboard'),
]
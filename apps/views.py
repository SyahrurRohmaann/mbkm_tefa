from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.cache import never_cache
from .forms import MahasiswaRegistrationForm
from .models import Mahasiswa

def landing(request):
    return render(request, 'landing.html')

@never_cache
def register_view(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('admin_dashboard')
        return redirect('mahasiswa_dashboard')
    
    if request.method == 'POST':
        form = MahasiswaRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Pendaftaran berhasil!')
            return redirect('mahasiswa_dashboard')
    else:
        form = MahasiswaRegistrationForm()
    
    return render(request, 'register.html', {'form': form})

@never_cache
def login_view(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('admin_dashboard')
        return redirect('mahasiswa_dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            if user.is_staff:
                return redirect('admin_dashboard')
            return redirect('mahasiswa_dashboard')
        else:
            messages.error(request, 'Username atau password salah')
    
    return render(request, 'login.html')

@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'Anda telah logout')
    return redirect('landing')

@login_required
def mahasiswa_dashboard(request):
    if request.user.is_staff:
        return redirect('admin_dashboard')
    
    try:
        mahasiswa = Mahasiswa.objects.get(user=request.user)
    except Mahasiswa.DoesNotExist:
        messages.error(request, 'Data mahasiswa tidak ditemukan')
        return redirect('landing')
    
    context = {
        'mahasiswa': mahasiswa
    }
    return render(request, 'mahasiswa_dashboard.html', context)

@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        messages.error(request, 'Anda tidak memiliki akses ke halaman ini')
        return redirect('mahasiswa_dashboard')
    
    mahasiswa_list = Mahasiswa.objects.all()
    context = {
        'mahasiswa_list': mahasiswa_list,
        'total_pendaftar': mahasiswa_list.count()
    }
    return render(request, 'admin_dashboard.html', context)
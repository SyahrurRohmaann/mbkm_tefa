from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Mahasiswa

class MahasiswaRegistrationForm(UserCreationForm):
    nama = forms.CharField(
        max_length=200,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Nama Lengkap'
        })
    )
    nim = forms.CharField(
        max_length=20,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'NIM'
        })
    )
    semester = forms.ChoiceField(
        choices=Mahasiswa.SEMESTER_CHOICES,
        required=True,
        widget=forms.Select(attrs={
            'class': 'form-input'
        })
    )
    divisi = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Divisi (contoh: IT, Marketing, HR)'
        })
    )
    
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2', 'nama', 'nim', 'semester', 'divisi']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Username'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Password'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Konfirmasi Password'
        })
    
    def clean_nim(self):
        nim = self.cleaned_data.get('nim')
        if not nim.startswith('E') or not nim[1:].isdigit():
            raise forms.ValidationError('NIM harus diawali dengan "E" diikuti angka (contoh: E41234567)')
        if Mahasiswa.objects.filter(nim=nim).exists():
            raise forms.ValidationError("NIM sudah terdaftar")
        return nim
    
    def clean_nama(self):
        nama = self.cleaned_data.get('nama')
        if len(nama) < 3:
            raise forms.ValidationError("Nama minimal 3 karakter")
        return nama
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_staff = False
        if commit:
            user.save()
            Mahasiswa.objects.create(
                user=user,
                nama=self.cleaned_data['nama'],
                nim=self.cleaned_data['nim'],
                semester=self.cleaned_data['semester'],
                divisi=self.cleaned_data['divisi']
            )
        return user
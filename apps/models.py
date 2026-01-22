from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator

class Mahasiswa(models.Model):
    SEMESTER_CHOICES = [
        (2, 'Semester 2'),
        (4, 'Semester 4'),
        (6, 'Semester 6'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nama = models.CharField(max_length=200)
    nim = models.CharField(
        max_length=20, 
        unique=True,
        validators=[
            RegexValidator(
                regex='^E[0-9]+$',
                message='NIM harus diawali dengan "E" diikuti angka (contoh: E41234567)',
            )
        ]
    )
    semester = models.IntegerField(choices=SEMESTER_CHOICES)
    divisi = models.CharField(max_length=100)
    tanggal_daftar = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Mahasiswa"
        ordering = ['-tanggal_daftar']
    
    def __str__(self):
        return f"{self.nama} - {self.nim}"
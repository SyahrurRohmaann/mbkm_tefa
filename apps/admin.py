from django.contrib import admin
from .models import Mahasiswa

@admin.register(Mahasiswa)
class MahasiswaAdmin(admin.ModelAdmin):
    list_display = ['nama', 'nim', 'semester', 'divisi', 'tanggal_daftar']
    list_filter = ['semester', 'divisi', 'tanggal_daftar']
    search_fields = ['nama', 'nim', 'divisi']
    readonly_fields = ['tanggal_daftar']
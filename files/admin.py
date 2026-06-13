from django.contrib import admin
from .models import SharedFile
@admin.register(SharedFile)
class SharedFileAdmin(admin.ModelAdmin):
    list_display = ['original_name', 'uploader', 'file_type', 'file_size', 'uploaded_at']

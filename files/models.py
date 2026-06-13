import os
from django.db import models
from django.conf import settings

def validate_file_extension(value):
    from django.core.exceptions import ValidationError
    ext = os.path.splitext(value.name)[1].lower()
    allowed = settings.ALLOWED_FILE_EXTENSIONS
    if ext not in allowed:
        raise ValidationError(f'File type {ext} not allowed.')

class SharedFile(models.Model):
    uploader = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='uploaded_files')
    room_id = models.CharField(max_length=100, blank=True)
    file = models.FileField(upload_to='shared_files/', validators=[validate_file_extension])
    original_name = models.CharField(max_length=255)
    file_size = models.PositiveIntegerField(default=0)
    file_type = models.CharField(max_length=50, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.original_name

    class Meta:
        ordering = ['-uploaded_at']

    def save(self, *args, **kwargs):
        if self.file:
            self.original_name = os.path.basename(self.file.name)
            self.file_size = self.file.size
            self.file_type = os.path.splitext(self.file.name)[1].lower()
        super().save(*args, **kwargs)

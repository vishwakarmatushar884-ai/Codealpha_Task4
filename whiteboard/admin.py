from django.contrib import admin
from .models import WhiteboardAction
@admin.register(WhiteboardAction)
class WhiteboardActionAdmin(admin.ModelAdmin):
    list_display = ['room_id', 'user', 'timestamp']

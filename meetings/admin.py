from django.contrib import admin
from .models import Meeting, MeetingParticipantLog
@admin.register(Meeting)
class MeetingAdmin(admin.ModelAdmin):
    list_display = ['title', 'host', 'status', 'start_time', 'created_at']
admin.site.register(MeetingParticipantLog)

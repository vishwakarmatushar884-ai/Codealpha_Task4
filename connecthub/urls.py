from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/meetings/', include('meetings.urls')),
    path('api/files/', include('files.urls')),
    # Serve frontend pages
    path('', TemplateView.as_view(template_name='index.html'), name='landing'),
    path('login/', TemplateView.as_view(template_name='login.html'), name='login_page'),
    path('register/', TemplateView.as_view(template_name='register.html'), name='register_page'),
    path('dashboard/', TemplateView.as_view(template_name='dashboard.html'), name='dashboard'),
    path('meeting/<str:room_id>/', TemplateView.as_view(template_name='meeting_room.html'), name='meeting_room'),
    path('whiteboard/<str:room_id>/', TemplateView.as_view(template_name='whiteboard.html'), name='whiteboard'),
    path('profile/', TemplateView.as_view(template_name='profile.html'), name='profile_page'),
    path('files/', TemplateView.as_view(template_name='files.html'), name='files_page'),
    path('history/', TemplateView.as_view(template_name='history.html'), name='history'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) \
  + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

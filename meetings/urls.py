from django.urls import path
from .views import (MeetingListCreateView, MeetingDetailView, JoinMeetingView,
                    LeaveMeetingView, MeetingByRoomView, UpcomingMeetingsView, RecentMeetingsView)
urlpatterns = [
    path('', MeetingListCreateView.as_view(), name='meeting_list'),
    path('<int:pk>/', MeetingDetailView.as_view(), name='meeting_detail'),
    path('room/<uuid:room_id>/', MeetingByRoomView.as_view(), name='meeting_by_room'),
    path('room/<uuid:room_id>/join/', JoinMeetingView.as_view(), name='join_meeting'),
    path('room/<uuid:room_id>/leave/', LeaveMeetingView.as_view(), name='leave_meeting'),
    path('upcoming/', UpcomingMeetingsView.as_view(), name='upcoming_meetings'),
    path('recent/', RecentMeetingsView.as_view(), name='recent_meetings'),
]

from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from django.utils import timezone
from .models import Meeting, MeetingParticipantLog
from .serializers import MeetingSerializer, MeetingParticipantLogSerializer

class MeetingListCreateView(generics.ListCreateAPIView):
    serializer_class = MeetingSerializer

    def get_queryset(self):
        return Meeting.objects.filter(
            host=self.request.user
        ) | Meeting.objects.filter(participants=self.request.user)

class MeetingDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = MeetingSerializer

    def get_queryset(self):
        return Meeting.objects.filter(host=self.request.user)

class JoinMeetingView(APIView):
    def post(self, request, room_id):
        try:
            meeting = Meeting.objects.get(room_id=room_id)
        except Meeting.DoesNotExist:
            return Response({'error': 'Meeting not found.'}, status=404)
        meeting.participants.add(request.user)
        if meeting.status == 'scheduled':
            meeting.status = 'active'
            meeting.save(update_fields=['status'])
        MeetingParticipantLog.objects.create(meeting=meeting, user=request.user)
        return Response(MeetingSerializer(meeting, context={'request': request}).data)

class LeaveMeetingView(APIView):
    def post(self, request, room_id):
        try:
            meeting = Meeting.objects.get(room_id=room_id)
        except Meeting.DoesNotExist:
            return Response({'error': 'Meeting not found.'}, status=404)
        log = MeetingParticipantLog.objects.filter(
            meeting=meeting, user=request.user, left_at=None
        ).last()
        if log:
            log.left_at = timezone.now()
            log.save()
        if meeting.host == request.user:
            meeting.status = 'ended'
            meeting.end_time = timezone.now()
            meeting.save(update_fields=['status', 'end_time'])
        return Response({'message': 'Left meeting.'})

class MeetingByRoomView(APIView):
    def get(self, request, room_id):
        try:
            meeting = Meeting.objects.get(room_id=room_id)
        except Meeting.DoesNotExist:
            return Response({'error': 'Meeting not found.'}, status=404)
        return Response(MeetingSerializer(meeting, context={'request': request}).data)

class UpcomingMeetingsView(generics.ListAPIView):
    serializer_class = MeetingSerializer
    def get_queryset(self):
        now = timezone.now()
        return (Meeting.objects.filter(host=self.request.user, start_time__gte=now) |
                Meeting.objects.filter(participants=self.request.user, start_time__gte=now)).order_by('start_time')

class RecentMeetingsView(generics.ListAPIView):
    serializer_class = MeetingSerializer
    def get_queryset(self):
        return (Meeting.objects.filter(host=self.request.user) |
                Meeting.objects.filter(participants=self.request.user)).order_by('-created_at')[:10]

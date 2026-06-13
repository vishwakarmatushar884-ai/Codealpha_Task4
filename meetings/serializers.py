from rest_framework import serializers
from .models import Meeting, MeetingParticipantLog
from accounts.serializers import UserSerializer

class MeetingSerializer(serializers.ModelSerializer):
    host_detail = UserSerializer(source='host', read_only=True)
    participants_detail = UserSerializer(source='participants', many=True, read_only=True)
    room_id = serializers.UUIDField(read_only=True)

    class Meta:
        model = Meeting
        fields = ['id', 'room_id', 'title', 'description', 'host', 'host_detail',
                  'participants', 'participants_detail', 'start_time', 'end_time',
                  'status', 'created_at']
        read_only_fields = ['id', 'room_id', 'created_at', 'host']

    def create(self, validated_data):
        validated_data['host'] = self.context['request'].user
        participants = validated_data.pop('participants', [])
        meeting = Meeting.objects.create(**validated_data)
        if participants:
            meeting.participants.set(participants)
        return meeting

class MeetingParticipantLogSerializer(serializers.ModelSerializer):
    user_detail = UserSerializer(source='user', read_only=True)
    class Meta:
        model = MeetingParticipantLog
        fields = ['id', 'user', 'user_detail', 'joined_at', 'left_at']

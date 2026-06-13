from rest_framework import serializers
from .models import SharedFile
from accounts.serializers import UserSerializer

class SharedFileSerializer(serializers.ModelSerializer):
    uploader_detail = UserSerializer(source='uploader', read_only=True)
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = SharedFile
        fields = ['id', 'uploader', 'uploader_detail', 'room_id', 'file', 'file_url',
                  'original_name', 'file_size', 'file_type', 'uploaded_at']
        read_only_fields = ['id', 'uploader', 'original_name', 'file_size', 'file_type', 'uploaded_at']

    def get_file_url(self, obj):
        request = self.context.get('request')
        if obj.file and request:
            return request.build_absolute_uri(obj.file.url)
        return None

    def create(self, validated_data):
        validated_data['uploader'] = self.context['request'].user
        return super().create(validated_data)

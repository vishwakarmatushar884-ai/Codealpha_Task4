import os
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.http import FileResponse
from .models import SharedFile
from .serializers import SharedFileSerializer

class FileUploadView(generics.CreateAPIView):
    serializer_class = SharedFileSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        instance = serializer.save(uploader=request.user)
        return Response(SharedFileSerializer(instance, context={'request': request}).data, status=201)

class FileListView(generics.ListAPIView):
    serializer_class = SharedFileSerializer

    def get_queryset(self):
        room_id = self.request.query_params.get('room_id')
        qs = SharedFile.objects.all()
        if room_id:
            qs = qs.filter(room_id=room_id)
        return qs

class FileDownloadView(APIView):
    def get(self, request, pk):
        try:
            f = SharedFile.objects.get(pk=pk)
        except SharedFile.DoesNotExist:
            return Response({'error': 'File not found.'}, status=404)
        return FileResponse(f.file.open('rb'), as_attachment=True, filename=f.original_name)

class FileDeleteView(generics.DestroyAPIView):
    def get_queryset(self):
        return SharedFile.objects.filter(uploader=self.request.user)

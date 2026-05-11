from django.shortcuts import render, get_object_or_404
from django.http import FileResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Folders, Files
from .serializers import FileListSerializer

def home(request):
    return render(request, "home.html")

class HandleFileUploadView(APIView):

    def post(self, request):
        serializer = FileListSerializer(data=request.data)

        if serializer.is_valid():
            data = serializer.save()
            return Response({
                "status": 200,
                "message": "Uploaded successfully",
                "folder": data["folder"],
                "share_link": request.build_absolute_uri(f"/share/{data['folder']}/")
            })

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

def share_folder(request, uid):
    folder = get_object_or_404(Folders, uid=uid)
    files = Files.objects.filter(folder=folder)

    return render(request, "share.html", {
        "folder": folder,
        "files": files,
        "share_link": request.build_absolute_uri()
    })

def download_file(request, file_id):
    file_obj = get_object_or_404(Files, id=file_id)
    return FileResponse(open(file_obj.file.path, "rb"), as_attachment=True)
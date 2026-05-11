from rest_framework import serializers
from .models import Files, Folders


class FileListSerializer(serializers.Serializer):
    files = serializers.ListField(
        child=serializers.FileField()
    )

    def create(self, validated_data):
        folder = Folders.objects.create()
        files = validated_data.get("files")

        for file in files:
            Files.objects.create(folder=folder, file=file)

        return {
            "folder": str(folder.uid)
        }
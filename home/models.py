import os
import uuid
from django.db import models


class Folders(models.Model):
    uid = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)


def upload_path(instance, filename):
    return os.path.join(str(instance.folder.uid), filename)


class Files(models.Model):
    folder = models.ForeignKey(Folders, on_delete=models.CASCADE, related_name="files")
    file = models.FileField(upload_to=upload_path)
    created_at = models.DateTimeField(auto_now_add=True)
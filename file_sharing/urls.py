from django.contrib import admin
from django.urls import path

from django.conf import settings
from django.conf.urls.static import static

from home.views import home, HandleFileUploadView, share_folder, download_file

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', home, name='home'),

    path('handle/', HandleFileUploadView.as_view(), name='upload'),

    path('share/<uuid:uid>/', share_folder, name='share'),

    path('download/<int:file_id>/', download_file, name='download'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
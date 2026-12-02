from django.contrib import admin
from django.urls import path

from albuns.views import api_album, api_resumo

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/album/", api_album, name="api_album"),
    path("api/album/resumo/", api_resumo, name="api_resumo"),
]

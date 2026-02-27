from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('hub.urls')),   # rotas da API do app hub
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),
]
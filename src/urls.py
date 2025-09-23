from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include([
        path('user/', include('src.apps.users.urls')),
        path('auth/', include('src.apps.auth.urls')),
    ])),
]

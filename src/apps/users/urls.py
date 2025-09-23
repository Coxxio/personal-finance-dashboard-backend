from django.urls import path

from src.apps.users.api.UserCreateUpdateView import UserCreateUpdate

urlpatterns = [
    path('', UserCreateUpdate.as_view(), name='user_list_create'),
]

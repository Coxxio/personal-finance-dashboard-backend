from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated

from src.helpers.ApiResponses import ApiResponses
from src.apps.users.api.UserSerializer import UserSerializer
from src.apps.users.models import UserModel


class UserCreate(generics.CreateAPIView):
    serializer_class = UserSerializer

    def post(self, request):
        user_serializer = self.serializer_class(data=request.data)
        if user_serializer.is_valid():
            user_serializer.save()
            return ApiResponses.created("User created", user_serializer.data)
        return ApiResponses.badRequest("Error", user_serializer.errors)

class UserUpdate(generics.UpdateAPIView):
    def patch(self, request):
        user = UserModel.objects.filter(id=request.user.id).first()
        if user:
            user_serializer = UserSerializer(user, request.data, partial=True)
            if user_serializer.is_valid():
                user_serializer.save()
                return ApiResponses.accepted("User updated", user_serializer.data)
            else:
                return ApiResponses.badRequest("Error", user_serializer.errors)
        return ApiResponses.notFound("User not found")

class UserCreateUpdate(UserCreate, UserUpdate):
    def get_permissions(self):
        if self.request.method == 'POST':
            return [AllowAny()]
        return [IsAuthenticated()]
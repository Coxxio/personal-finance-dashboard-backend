from django.contrib.auth import authenticate

from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from ..users.models import UserModel
from ..users.api.UserSerializer import UserSerializer
from src.helpers.ApiResponses import ApiResponses


class Login(TokenObtainPairView):
    serializer_class = TokenObtainPairSerializer

    def post(self, request, *args, **kwargs):
        email = request.data.get('email', '')
        password = request.data.get('password', '')
        try:
            user = authenticate(
                email=email,
                password=password
            )
            if user:
                login_serializer = self.serializer_class(data=request.data)
                if login_serializer.is_valid():
                    user_serializer = UserSerializer(user)
                    token = login_serializer.validated_data.get('access')
                    return ApiResponses.success("User logged in", {"user": user_serializer.data, "token": token} )
                else:
                    return ApiResponses.badRequest("Error", user_serializer.errors)
            else:
                return ApiResponses.notFound("User not found")
        except AttributeError:
            return ApiResponses.badRequest("Email or password not found")


class Logout(GenericAPIView):
    def post(self, request, *args, **kwargs):
        id = ObjectId(request.user.id)
        user = UserModel.objects.filter(id=id).first()
        if user:
            return ApiResponses.accepted("User logged out")
        return ApiResponses.notFound("User not found")


class AuthMe(GenericAPIView):
    def get(self, request, *args, **kwargs):
        id = ObjectId(request.user.id)
        user = UserModel.objects.filter(id=id).first()
        if user:
            user_serializer = UserSerializer(user)
            return ApiResponses.success("User logged in", {"user": user_serializer.data, "token": request.user.token})
        return ApiResponses.notFound("User not found")

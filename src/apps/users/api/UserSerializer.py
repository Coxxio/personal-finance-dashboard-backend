from rest_framework import serializers

from src.apps.users.models import UserModel
from src.apps.users.api.passwordValidator import ValidatePassword

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        validators=[ValidatePassword()])

    class Meta:
        model = UserModel
        fields = ('id', 'email', 'password', 'fullName',
                  'createdAt', 'updatedAt', 'deletedAt')

    def create(self, validated_data):
        user = UserModel(**validated_data)
        user.set_password(validated_data['password'])
        user.save()
        return user

    def update(self, instance, validated_data):
        return super().update(instance, validated_data)

    def to_representation(self, instance):
        return {
            'id': str(instance.id),
            'email': instance.email,
            'fullName': instance.fullName,
            'createdAt': instance.createdAt,
            'updatedAt': instance.updatedAt,
            'deletedAt': instance.deletedAt,
        }
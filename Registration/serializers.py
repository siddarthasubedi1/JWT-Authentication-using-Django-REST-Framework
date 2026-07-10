from rest_framework import serializers
from Registration.models import *


class UserRegistrationSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(
        max_length=255, style={"input_type": "password"}, write_only=True
    )

    class Meta:
        models = MyUser
        fields = ["email", "name", "tc", "password", "password2"]
        extra_kwargs = {"password": {"write_only": True}}


# validation
# validation Password and confirm password is same or not
def validate(self, attrs):

    return super().validate(attrs)

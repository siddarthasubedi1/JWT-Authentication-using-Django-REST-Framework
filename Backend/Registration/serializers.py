from rest_framework import serializers
from Registration.models import MyUser  # It's better practice to import explicitly

from django.utils.encoding import smart_str, force_bytes, DjangoUnicodeDecodeError
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from Registration import utils
from django.core.mail import send_mail
from Registration.utils import Util


class UserRegistrationSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(
        max_length=255, style={"input_type": "password"}, write_only=True
    )

    class Meta:
        model = MyUser
        fields = ["email", "name", "tc", "password", "password2"]
        extra_kwargs = {"password": {"write_only": True}}

    # Indented properly inside the class
    # validation for same password and confirm password

    def validate(self, attrs):
        password = attrs.get("password")
        password2 = attrs.get("password2")

        if password != password2:
            raise serializers.ValidationError({"password": "Passwords do not match."})

        return attrs

    # Indented properly inside the class
    def create(self, validated_data):
        # Remove password2 so Django doesn't try to save it to the database
        # validated_data.pop("password2", None)

        # Use create_user so the password gets safely hashed in the DB
        return MyUser.objects.create_user(**validated_data)


# Show All Users Serializer
class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = MyUser

        fields = [
            "id",
            "email",
            "name",
            "tc",
            "is_active",
            "is_admin",
        ]


# create login serializer
class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField(max_length=255)

    class Meta:
        model = MyUser
        fields = ["email", "password"]


# create profile serializer
class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = MyUser
        fields = ["id", "email", "name", "tc", "is_active", "is_admin"]


# password change serializer
class UserPasswordChangeSerializer(serializers.Serializer):
    password = serializers.CharField(
        max_length=255, style={"input_type": "password"}, write_only=True
    )
    password2 = serializers.CharField(
        max_length=255, style={"input_type": "password"}, write_only=True
    )

    class Meta:
        fields = ["password", "password2"]

    def validate(self, attrs):

        password = attrs.get("password")
        password2 = attrs.get("password2")

        # fetch user using context from view(UserPasswordChangeView)
        user = self.context.get("user")
        if password != password2:
            raise serializers.ValidationError({"password": "Passwords do not match."})
        user.set_password(password)
        user.save()
        return attrs


# create email send while reset password
# class SendPasswordResetEmailSerializer(serializers.Serializer):
#     email = serializers.CharField(max_length=255)

#     class Meta:
#         fields = ["email"]

#     def validate(self, attrs):
#         email = attrs.get("email")
#         if MyUser.objects.filter(email=email).exists():
#             user = MyUser.objects.get(email=email)
#             user_id = urlsafe_base64_encode(force_bytes(user.id))
#             print("encoded user id", user_id)

#             token = PasswordResetTokenGenerator().make_token(user)
#             print("Generated password reset token", token)

#             link = "http://localhost:3000/api/user/reser/" + user_id + "/" + token
#             print("password reset link", link)
#             # return attrs

#             # implement send email logic here using Django's send_mail function or any other email service
#             data = {
#                 "subject": "Reset your password",
#                 "body": "Click the link below to reset your password\n" + link,
#                 "to_email": user.email,
#             }
#             Util.send_email(data)

#             return attrs

#         else:
#             raise serializers.ValidationErrors("You are not a registered user")


class SendPasswordResetEmailSerializer(serializers.Serializer):
    email = serializers.CharField(max_length=255)

    class Meta:
        fields = ["email"]

    def validate(self, attrs):
        email = attrs.get("email")
        if MyUser.objects.filter(email=email).exists():
            user = MyUser.objects.get(email=email)
            user_id = urlsafe_base64_encode(force_bytes(user.id))
            print("encoded user is:", user_id)
            token = PasswordResetTokenGenerator().make_token(user)
            print("generated token:", token)

            # link = "http://localhost:3000/api/user/reset/" + user_id + "/" + token
            link = f"http://localhost:8000/api/user/reset/{user_id}/{token}"

            print("Password reset link:", link)

            # send email — this now actually runs
            data = {
                "subject": "Reset your password",
                "body": "Click the link below to reset your password\n" + link,
                "to_email": user.email,
            }
            Util.send_email(data)

            return attrs
        else:
            raise serializers.ValidationError("You are not a registered user")


class UserPasswordResetSerializer(serializers.Serializer):
    password = serializers.CharField(
        max_length=255, style={"input_type": "password"}, write_only=True
    )
    password2 = serializers.CharField(
        max_length=255, style={"input_type": "password"}, write_only=True
    )

    class Meta:
        fields = ["password", "password2"]

    def validate(self, attrs):

        try:
            password = attrs.get("password")
            password2 = attrs.get("password2")
            # fetch user using context from view(UserPasswordChangeView)
            user_id = self.context.get("user_id")
            token = self.context.get("token")
            if password != password2:
                raise serializers.ValidationError(
                    {"password": "Password does not match."}
                )
            id = smart_str(urlsafe_base64_decode(user_id))
            user = MyUser.objects.get(id=id)
            if not PasswordResetTokenGenerator().check_token(user, token):
                raise serializers.ValidationError("Token is not valid or expired")
            user.set_password(password)
            user.save()
            return attrs
        except DjangoUnicodeDecodeError as identifier:
            PasswordResetTokenGenerator().check_token(user, token)
            raise serializers.ValidationError("Token is not valid or Expired")

from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from Registration.serializers import (
    UserRegistrationSerializer,
    UserLoginSerializer,
    UserProfileSerializer,
    UserPasswordChangeSerializer,
)
from Registration.models import MyUser
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.permissions import IsAuthenticated


# generate token manually
def get_tokens_for_user(user):
    if not user.is_active:
        raise AuthenticationFailed("User is not active")

    refresh = RefreshToken.for_user(user)

    return {
        "refresh": str(refresh),
        "access": str(refresh.access_token),
    }


class UserRegistrationView(APIView):
    def get(self, request, format=None):
        users = MyUser.objects.all()
        serializer = UserRegistrationSerializer(users, many=True)

        # Combine everything into a single data dictionary
        response_data = {"message": "All Registration", "users": serializer.data}

        return Response(response_data, status=status.HTTP_200_OK)

    def post(self, request, format=None):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            user = serializer.save()
            token = get_tokens_for_user(user)
            return Response(
                {"token": token, "message": "Registration Successful"},
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserLoginView(APIView):
    def post(self, request, format=None):
        email = request.data.get("email")
        password = request.data.get("password")

        try:
            user = MyUser.objects.get(email=email)

            if user is not None and user.check_password(password):
                token = get_tokens_for_user(user)

                return Response(
                    {"token": token, "message": "Login Successful"},
                    status=status.HTTP_200_OK,
                )
            else:
                return Response(
                    {
                        "errors": {
                            "non_field_errors": ["Email or Password is not valid"]
                        }
                    },
                    status=status.HTTP_400_BAD_REQUEST,  # 2. Corrected to 400 Bad Request
                )
        except MyUser.DoesNotExist:
            return Response(
                {"message": "User does not exist"}, status=status.HTTP_404_NOT_FOUND
            )


# class UserLoginView(APIView):

#     def post(self, request, format=None):
#         serializer = UserLoginSerializer(data=request.data)

#         if serializer.is_valid(raise_exception=True):
#             # 1. Pull from validated_data instead of data
#             email = serializer.validated_data.get("email")
#             password = serializer.validated_data.get("password")

#             user = authenticate(email=email, password=password)

#             if user is not None:
#                 return Response(
#                     {"message": "Login Successful"}, status=status.HTTP_200_OK
#                 )
#             else:
#                 return Response(
#                     {
#                         "errors": {
#                             "non_field_errors": ["Email or Password is not valid"]
#                         }
#                     },
#                     status=status.HTTP_400_BAD_REQUEST,  # 2. Corrected to 400 Bad Request
#                 )

#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserProfileView(APIView):

    permission_classes = [
        IsAuthenticated
    ]  # Allow only authenticated users to access this view

    def get(self, request, format=None):
        user = request.user
        serializer = UserProfileSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)
        # return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserPasswordChangeView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, format=None):
        serializer = UserPasswordChangeSerializer(
            data=request.data, context={"user": request.user}
        )
        if serializer.is_valid(raise_exception=True):
            return Response(
                {"message": "Password Changed Successful"},
                status=status.HTTP_200_OK,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

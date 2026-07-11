from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from Registration.serializers import UserRegistrationSerializer, UserLoginSerializer
from Registration.models import MyUser
from django.contrib.auth import authenticate


class UserRegistrationView(APIView):
    def get(self, request, format=None):
        users = MyUser.objects.all()
        serializer = UserRegistrationSerializer(users, many=True)

        # Combine everything into a single data dictionary
        response_data = {"message": "All Registration", "users": serializer.data}

        return Response(response_data, status=status.HTTP_200_OK)

    def post(self, request, format=None):
        user = UserRegistrationSerializer(data=request.data)
        if user.is_valid(raise_exception=True):
            user.save()
            return Response(
                {"message": "Registration Successful"}, status=status.HTTP_201_CREATED
            )
        return Response(user.errors, status=status.HTTP_400_BAD_REQUEST)


class UserLoginView(APIView):
    def post(self, request, format=None):
        email = request.data.get("email")
        password = request.data.get("password")

        try:
            user = MyUser.objects.get(email=email)

            if user is not None and user.check_password(password):
                return Response(
                    {"message": "Login Successful"}, status=status.HTTP_200_OK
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

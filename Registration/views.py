from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from Registration.serializers import UserRegistrationSerializer


class UserRegistrationView(APIView):
    def get(self, request, format=None):
        user = UserRegistrationSerializer(data=request.data)
        if user.is_valid():
            user.save()
        return Response({"message": "Registration Successful"})

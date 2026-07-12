from rest_framework import serializers
from Registration.models import MyUser  # It's better practice to import explicitly


class UserRegistrationSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(
        max_length=255, style={"input_type": "password"}, write_only=True
    )

    class Meta:
        model = MyUser  # <--- Fixed: changed 'models' to 'model'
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

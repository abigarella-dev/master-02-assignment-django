from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    # Declared by hand so that suplicates return 409 instead of 400
    username = serializers.CharField(min_length = 3, max_length = 50)
    email = serializers.EmailField(max_length = 255)

    class Meta:
        model = User
        fields = ["id", "username", "email", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate(self, attrs):
        # A PATCH without any field is rejected
        if self.partial and not attrs:
            raise serializers.ValidationError({"detail": "No fields to update"})
        return attrs
    
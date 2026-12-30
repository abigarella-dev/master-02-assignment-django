from rest_framework import serializers
from .models import FavoriteStreamer, twitch_login_validator

class FavoriteSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(read_only = True)
    twitch_login = serializers.CharField(
        max_length = 25,
        validators = [twitch_login_validator]
    )

    class Meta:
        model = FavoriteStreamer
        fields = ["id", "user_id", "twitch_login", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_twitch_login(self, value):
        return value.lower()
    
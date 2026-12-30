from rest_framework import serializers

class StreamerInfoSerializer(serializers.Serializer):
    twitch_id = serializers.CharField()
    login = serializers.CharField()
    display_name = serializers.CharField()
    is_live = serializers.BooleanField()
    stream_title = serializers.CharField(allow_null = True)
    game_name = serializers.CharField(allow_null = True)
    viewer_count = serializers.IntegerField(allow_null = True)

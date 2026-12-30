import re
from django.shortcuts import render
from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema
from rest_framework.exceptions import NotFound, ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView
from users.models import User
from .serializers import StreamerInfoSerializer
from .services import get_streamers_info

# Create your views here.

class StreamerDetailView(APIView):
    @extend_schema(responses = StreamerInfoSerializer)
    def get(self, request, login):
        if not re.fullmatch(r"[A-Za-z0-9_]{1,25}", login):
            raise ValidationError({"login": "Invalid Twitch login"})

        info = get_streamers_info([login.lower()])
        if not info:
            raise NotFound("Streamer not found on Twitch")
        return Response(StreamerInfoSerializer(info[0]).data)

class FavoritesStatusView(APIView):
    @extend_schema(responses = StreamerInfoSerializer(many = True))
    def get(self, request, user_id):
        user = get_object_or_404(User, pk = user_id)
        logins = list(user.favorites.values_list("twitch_login", flat = True))
        info = get_streamers_info(logins)
        return Response(StreamerInfoSerializer(info, many = True).data)
    
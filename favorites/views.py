from django.shortcuts import render
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404
from rest_framework import mixins, status, viewsets
from rest_framework.exceptions import NotFound
from rest_framework.response import Response
from core.exceptions import Conflict
from twitch.services import streamer_exists
from users.models import User
from .models import FavoriteStreamer
from .serializers import FavoriteSerializer

# Create your views here.

class FavoriteViewSet(
    mixins.ListModelMixin, mixins.CreateModelMixin, viewsets.GenericViewSet
):
    serializer_class = FavoriteSerializer

    def get_user(self):
        return get_object_or_404(User, pk = self.kwargs["user_id"])

    def get_queryset(self):
        # Needed so that Swagger cam generate the documentation
        if getattr(self, "swagger_fake_view", False):
            return FavoriteStreamer.objects.none()
        return self.get_user().favorites.all()

    def perform_create(self, serializer):
        user = self.get_user()
        login = serializer. validated_data["twitch_login"]

        if not streamer_exists(login):
            raise NotFound("Streamer not found on Twitch.")

        try:
            with transaction.atomic():
                serializer.save(user = user)
        except IntegrityError:
            raise Conflict("This streamer is already in the user's favorites.")

    def destroy(self, request, user_id, twitch_login):
        deleted, _ = self.get_user().favorites.filter(
            twitch_login = twitch_login.lower()
        ).delete()

        if not deleted:
            raise NotFound("Favorite not found.")
        return Response(status = status.HTTP_204_NO_CONTENT)

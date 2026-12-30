from django.shortcuts import render
from django.db import IntegrityError, transaction
from rest_framework import viewsets
from core.exceptions import Conflict
from .models import User
from .serializers import UserSerializer

# Create your views here.

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    lookup_value_regex = r"\d+"

    def perform_create(self, serializer):
        self._save(serializer)

    def perform_update(self, serializer):
        self._save(serializer)

    def _save(self, serializer):
        try:
            with transaction.atomic():
                serializer.save()

        except IntegrityError:
            raise Conflict("The username or email address already exists")

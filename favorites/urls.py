from django.urls import path
from .views import FavoriteViewSet

urlpatterns = [
    path(
        "users/<int:user_id>/favorites/",
        FavoriteViewSet.as_view({"get": "list", "post": "create"}),
    ),
    path(
        "users/<int:user_id>/favorites/<str:twitch_login>/",
        FavoriteViewSet.as_view({"delete": "destroy"}),
    ),
]

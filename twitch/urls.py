from django.urls import path
from .views import FavoritesStatusView, StreamerDetailView

urlpatterns = [
    path("twitch/streamers/<str:login>/", StreamerDetailView.as_view()),
    path("twitch/users/<int:user_id>/favorites/", FavoritesStatusView.as_view()),
]

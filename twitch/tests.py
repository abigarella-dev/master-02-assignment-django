from django.test import TestCase
from unittest.mock import patch
from .services import TwitchError

# Create your tests here.

URL = "/twitch/streamers/ibai/"

STREAMER = {
    "twitch_id": "1",
    "login": "ibai",
    "display_name": "Ibai",
    "is_live": False,
    "stream_title": None,
    "game_name": None,
    "viewer_count": None,
}


@patch("twitch.views.get_streamers_info", return_value=[STREAMER])
def test_streamer_info(mock_info, client):
    res = client.get(URL)
    assert res.status_code == 200
    assert res.data["login"] == "ibai"


@patch("twitch.views.get_streamers_info", return_value=[])
def test_unknown_streamer(mock_info, client):
    assert client.get(URL).status_code == 404


@patch("twitch.views.get_streamers_info", side_effect=TwitchError("Down"))
def test_twitch_failure(mock_info, client):
    assert client.get(URL).status_code == 502


def test_invalid_login(client):
    assert client.get("/twitch/streamers/bad-name/").status_code == 400


@patch("twitch.views.get_streamers_info", return_value=[STREAMER])
def test_favorites_status(mock_info, client, user):
    res = client.get(f"/twitch/users/{user.pk}/favorites/")
    assert res.status_code == 200
    assert len(res.data) == 1

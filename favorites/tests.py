from django.test import TestCase
from unittest.mock import patch

# Create your tests here.

def url(user):
    return f"/users/{user.pk}/favorites/"


@patch("favorites.views.streamer_exists", return_value=True)
def test_add_and_duplicate(mock_exists, client, user):
    first = client.post(url(user), {"twitch_login": "Ibai"}, format="json")
    second = client.post(url(user), {"twitch_login": "ibai"}, format="json")
    assert first.status_code == 201
    assert first.data["twitch_login"] == "ibai"
    assert second.status_code == 409


def test_list_favorites(client, user):
    user.favorites.create(twitch_login="ibai")
    res = client.get(url(user))
    assert res.status_code == 200
    assert len(res.data) == 1


@patch("favorites.views.streamer_exists", return_value=False)
def test_unknown_streamer(mock_exists, client, user):
    res = client.post(url(user), {"twitch_login": "nobody"}, format="json")
    assert res.status_code == 404


def test_invalid_login(client, user):
    res = client.post(url(user), {"twitch_login": "bad name!"}, format="json")
    assert res.status_code == 400


def test_delete_favorite(client, user):
    user.favorites.create(twitch_login="ibai")
    res = client.delete(f"{url(user)}ibai/")
    assert res.status_code == 204


def test_delete_missing_favorite(client, user):
    res = client.delete(f"{url(user)}ibai/")
    assert res.status_code == 404

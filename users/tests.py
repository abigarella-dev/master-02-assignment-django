from django.test import TestCase
import pytest

# Create your tests here.

pytestmark = pytest.mark.django_db

def test_create_user(client):
    data = {"username": "pepe", "email": "pepe@example.com"}
    res = client.post("/users/", data, format="json")
    assert res.status_code == 201


def test_list_users(client, user):
    res = client.get("/users/")
    assert res.status_code == 200
    assert len(res.data) == 1


def test_duplicate_user(client, user):
    data = {"username": "maria", "email": "maria@example.com"}
    res = client.post("/users/", data, format="json")
    assert res.status_code == 409


def test_invalid_email(client):
    data = {"username": "pepe", "email": "no-valido"}
    res = client.post("/users/", data, format="json")
    assert res.status_code == 400


def test_unknown_user(client):
    res = client.get("/users/999999/")
    assert res.status_code == 404


def test_update_user(client, user):
    res = client.patch(f"/users/{user.pk}/", {"username": "nueva"}, format="json")
    assert res.status_code == 200
    assert res.data["username"] == "nueva"


def test_empty_patch(client, user):
    res = client.patch(f"/users/{user.pk}/", {}, format="json")
    assert res.status_code == 400


def test_delete_user(client, user):
    res = client.delete(f"/users/{user.pk}/")
    assert res.status_code == 204

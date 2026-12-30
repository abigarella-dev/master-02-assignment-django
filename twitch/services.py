import time
import requests
from django.conf import settings
from rest_framework.exceptions import APIException

TOKEN_URL = "https://id.twitch.tv/oauth2/token"
API_URL = "https://api.twitch.tv/helix"
TIMEOUT = 10
MAX_LOGINS = 100

_token = None
_expires_at = 0.0

class TwitchError(APIException):
    """Raised when something goes wrong while talking to Twitch."""

    status_code = 502
    default_detail = "Twitch error"

def get_app_token(force_refresh = False):
    global _token, _expires_at

    if not settings.TWITCH_CLIENT_ID or not settings.TWITCH_CLIENT_SECRET:
        raise TwitchError("Twitch credentials are not configured")

    if force_refresh or _token is None or time.time() >= _expires_at - 60:
        try:
            response = requests.post(
                TOKEN_URL,
                data = {
                    "client_id": settings.TWITCH_CLIENT_ID,
                    "client_secret": settings.TWITCH_CLIENT_SECRET,
                    "grant_type": "client_credentials",
                },
                timeout = TIMEOUT
            )

        except requests.RequestException:
            raise TwitchError("Could not reach Twitch to get an access token.")

        if response.status_code != 200:
            raise TwitchError("Twitch rejected the credentials.")

        data = response.json()
        _token = data["access_token"]
        _expires_at = time.time() + data["expires_in"]

    return _token

def _send(path, params, token):
    try:
        return requests.get(
            f"{API_URL}{path}",
            params = params,
            headers = {
                "Authorization": f"Bearer {token}",
                "Client-Id": settings.TWITCH_CLIENT_ID,
            },
            timeout = TIMEOUT
        )
    except requests.RequestException:
        raise TwitchError("Could not reach Twitch")

def _twitch_get(path, params):
    response = _send(path, params, get_app_token())

    if response.status_code == 401:
        response = _send(path, params, get_app_token(force_refresh = True))

    if response.status_code != 200:
        raise TwitchError(f"Twitch returned status {response.status_code}")

    return response.json()["data"]

def _get_by_logins(path, param_name, logins):
    results = []
    for i in range(0, len(logins), MAX_LOGINS):
        params = [(param_name, login) for login in logins[i:i + MAX_LOGINS]]
        results.extend(_twitch_get(path, params))
    return results

def streamer_exists(login):
    return len(_get_by_logins("/users", "login", [login])) > 0

def get_streamers_info(logins):
    if not logins:
        return []

    users = _get_by_logins("/users", "login", logins)
    streams = _get_by_logins("/streams", "user_login", logins)
    live = {stream["user_login"].lower(): stream for stream in streams}

    info = []
    for user in users:
        stream = live.get(user["login"].lower())
        info.append({
            "twitch_id": user["id"],
            "login": user["login"],
            "display_name": user["display_name"],
            "is_live": stream is not None,
            "stream_title": stream["title"] if stream else None,
            "game_name": stream["game_name"] if stream else None,
            "viewer_count": stream["viewer_count"] if stream else None,
        })
    return info

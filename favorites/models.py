from django.db import models
from django.core.validators import RegexValidator
from users.models import User

# Create your models here.

# Only letters, numbers and _ are permitted
twitch_login_validator = RegexValidator(
    regex = r"^[A-Za-z0-9_]+\Z",
    message = "Only letters, numbers and undersocres are allowed.",
)

class FavoriteStreamer(models.Model):
    # Django creates the column as user_id
    user = models.ForeignKey(User, on_delete = models.CASCADE, related_name = "favorites")
    twitch_login = models.CharField(max_length = 25, validators = [twitch_login_validator])
    created_at = models.DateTimeField(auto_now_add = True)

    class Meta:
        db_table = "favorite-streamers"
        ordering = ["created_at"]
        # A user cannot save the same streamer twice
        constraints = [
            models.UniqueConstraint(
                fields = ["user", "twitch_login"], 
                name = "unique_user_streamer"
            )
        ]

    def __str__(self):
        return f"{self.user} - {self.twitch_login}"
    
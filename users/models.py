from django.db import models
from django.core.validators import MinLengthValidator

# Create your models here.
class User(models.Model):
    username = models.CharField(
        max_length = 50, unique = True, validators = [MinLengthValidator(3)]
    )
    email = models.EmailField(max_length = 255, unique = True)
    created_at = models.DateTimeField(auto_now_add = True)

    class Meta:
        db_table = "users"
        ordering = ["id"]

    def __str__(self):
        return self.username

from django.db import models

# Create your models here.


class LoveLock(models.Model):
    correct_birth_year = models.CharField(max_length=4)

    def __str__(self):
        return self.correct_birth_year
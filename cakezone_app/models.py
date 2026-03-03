from django.db import models

class Team(models.Model):
    Name = models.CharField(max_length=100)
    Position = models.CharField(max_length=100)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.Name} - {self.Position} - {self.date}"

# Create your models here.

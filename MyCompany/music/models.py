from django.db import models

# Create your models here.
from django.db import models


class Artist(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name


class Album(models.Model):
    title = models.CharField(max_length=100)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    release_year = models.IntegerField()
    cover_color = models.CharField(max_length=20, default="#dedede")

    def __str__(self):
        return self.title


class Track(models.Model):
    title = models.CharField(max_length=100)
    album = models.ForeignKey(Album, on_delete=models.CASCADE)
    duration = models.CharField(max_length=10)
    genre = models.CharField(max_length=50)

    def __str__(self):
        return self.title
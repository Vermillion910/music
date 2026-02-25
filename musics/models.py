from django.db import models


class Artist(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    def __str__(self):
        return f"{self.name}({self.age})"

class Album(models.Model):
    name = models.CharField(max_length=100)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.name}({self.artist})"


class Track(models.Model):
    name = models.CharField(max_length=100)
    album = models.ForeignKey(Album, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.name}({self.album})"


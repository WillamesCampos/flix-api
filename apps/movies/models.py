from django.db import models

from apps.actors.models import Actor
from apps.core.models import BaseModel
from apps.genres.models import Genre


class Movie(BaseModel):
    title = models.CharField(max_length=500)
    genre = models.ForeignKey(
        Genre,
        on_delete=models.PROTECT,  # Prevents deleting a genre that is still referenced by movies.
        related_name='movies',  # Lets genre.movies return every movie linked to the genre.
    )
    release_date = models.DateField(null=True, blank=True)
    actors = models.ManyToManyField(
        Actor,
        related_name='movies',  # Lets actor.movies return every movie linked to the actor.
    )
    resume = models.TextField(null=True, blank=True)

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title

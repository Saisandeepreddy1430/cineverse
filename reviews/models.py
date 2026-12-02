from django.db import models
class Movie(models.Model):
    title = models.CharField(max_length=100)
    genre = models.CharField(max_length=50)
    release_year = models.IntegerField()
    description = models.TextField()
    poster = models.ImageField(upload_to='movie_posters/', blank=True, null=True)
    def __str__(self):
        return self.title
class Review(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    reviewer_name = models.CharField(max_length=100)
    comment = models.TextField()
    rating = models.IntegerField(
    choices=[(1, '1 Star'), (2, '2 Stars'), (3, '3 Stars'),
             (4, '4 Stars'), (5, '5 Stars')],
    default=5
)
    user = models.ForeignKey(
    'auth.User',
    on_delete=models.CASCADE,
    null=True,
    blank=True
)

    def __str__(self):
        return self.reviewer_name
class MovieCertificate(models.Model):
    movie = models.OneToOneField(Movie, on_delete=models.CASCADE)
    certificate = models.CharField(max_length=20)

    def __str__(self):
        return self.certificate
class Genre(models.Model):
    name = models.CharField(max_length=50)

    movies = models.ManyToManyField(Movie, related_name="genres")

    def __str__(self):
        return self.name
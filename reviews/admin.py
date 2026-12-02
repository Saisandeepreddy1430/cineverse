from django.contrib import admin
from .models import Movie, Review, MovieCertificate, Genre


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'genre', 'release_year')
    search_fields = ('title',)
    list_filter = ('release_year',)
    ordering = ('title',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('movie', 'reviewer_name')
    search_fields = ('reviewer_name',)


admin.site.register(MovieCertificate)
admin.site.register(Genre)
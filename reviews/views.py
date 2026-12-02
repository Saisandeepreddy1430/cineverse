from django.db.models import Avg
from django.contrib import messages
from django.shortcuts import render,redirect
from .forms import ReviewForm
from .models import Movie,Review
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator


def home(request):
    query = request.GET.get('q')
    sort = request.GET.get('sort')

    movies = Movie.objects.all()

    if query:
        movies = movies.filter(title__icontains=query)

    if sort == 'newest':
        movies = movies.order_by('-release_year')
    elif sort == 'oldest':
        movies = movies.order_by('release_year')
    else:
        movies = movies.order_by('release_year')


    paginator = Paginator(movies, 4)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'reviews/home.html', {
        'movies': page_obj,
        'page_obj': page_obj,
        'query': query,
        'sort': sort
    })


@login_required
def add_review(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.save()
         
            messages.success(request, 'Review submitted successfully!')
            return redirect('home')
    else:
        movie_id = request.GET.get('movie')
        form = ReviewForm(initial={'movie': movie_id})

    return render(request, 'reviews/add_review.html', {'form': form})

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'registration/signup.html', {'form': form})
def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)

    average_rating = movie.review_set.aggregate(
        Avg('rating')
    )['rating__avg']

    return render(request, 'reviews/movie_detail.html', {
        'movie': movie,
        'average_rating': average_rating
    })
@login_required
def delete_review(request, pk):
    review = get_object_or_404(Review, pk=pk, user=request.user)

    if request.method == 'POST':
        movie_id = review.movie.pk
        review.delete()
        messages.success(request, 'Review deleted successfully!')
        return redirect('movie_detail', pk=movie_id)

    return redirect('movie_detail', pk=review.movie.pk)
@login_required
def edit_review(request, pk):
    review = get_object_or_404(Review, pk=pk, user=request.user)

    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=review)

        if form.is_valid():
            form.save()
            messages.success(request, 'Review updated successfully!')
            return redirect('movie_detail', pk=review.movie.pk)

    else:
        form = ReviewForm(instance=review)

    return render(request, 'reviews/edit_review.html', {
        'form': form
    })
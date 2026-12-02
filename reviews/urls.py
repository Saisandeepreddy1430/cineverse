from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-review/', views.add_review, name='add_review'),
    path('signup/', views.signup, name='signup'),
    path('movie/<int:pk>/', views.movie_detail, name='movie_detail'),
    path('delete-review/<int:pk>/', views.delete_review, name='delete_review'),
    path('edit-review/<int:pk>/', views.edit_review, name='edit_review'),
]
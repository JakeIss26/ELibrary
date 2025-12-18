from django.urls import path
from . import views

urlpatterns = [
    path("health/", views.health),
    path("books/", views.books),
    path("books/<int:book_id>/", views.book_by_id),
    path("books/search/", views.search_books),
    path("books/search-indexed/", views.indexed_search_books),
    path("books/filter/year/", views.filter_by_year),
    path("books/filter/genre/", views.filter_by_genre),
    path("books/filter/pages/", views.filter_by_pages),
    path("books/sort/bubble/", views.bubble_sort_books),
    path("books/sort/merge/", views.merge_sort_books),
    path("books/sort/quick/", views.quick_sort_books),
]

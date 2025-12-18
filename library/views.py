import json
from django.http import JsonResponse, HttpResponseNotAllowed
from django.views.decorators.csrf import csrf_exempt

from .models import Book

from .indexes import TitleIndex

from .sorting import bubble_sort, merge_sort, quick_sort






title_index = TitleIndex()

def health(request):
    return JsonResponse({"status": "ok"})

def book_to_dict(b: Book) -> dict:
    return {
        "id": b.id,
        "title": b.title,
        "author": b.author,
        "year": b.year,
        "genre": b.genre,
        "pages": b.pages,
    }

@csrf_exempt
def books(request):
    if request.method == "GET":
        data = [book_to_dict(b) for b in Book.objects.all().order_by("id")]
        return JsonResponse({"items": data})

    if request.method == "POST":
        try:
            body = json.loads(request.body.decode("utf-8"))
        except Exception:
            return JsonResponse({"error": "Invalid JSON"}, status=400)

        required = ["title", "author", "year"]
        for k in required:
            if k not in body:
                return JsonResponse({"error": f"Missing field: {k}"}, status=400)

        b = Book.objects.create(
            title=str(body["title"]).strip(),
            author=str(body["author"]).strip(),
            year=int(body["year"]),
            genre=str(body.get("genre", "")).strip(),
            pages=int(body.get("pages", 0)),
        )
        return JsonResponse(book_to_dict(b), status=201)

    return HttpResponseNotAllowed(["GET", "POST"])

@csrf_exempt
def book_by_id(request, book_id: int):
    if request.method == "DELETE":
        deleted, _ = Book.objects.filter(id=book_id).delete()
        if deleted == 0:
            return JsonResponse({"error": "Not found"}, status=404)
        return JsonResponse({"deleted": True})

    return HttpResponseNotAllowed(["DELETE"])


def linear_search_by_title(books, title: str):
    result = []
    title = title.lower()

    for b in books:
        if title in b.title.lower():
            result.append(b)

    return result



def search_books(request):
    title = request.GET.get("title")
    if not title:
        return JsonResponse({"error": "title query param required"}, status=400)

    books = list(Book.objects.all())
    found = linear_search_by_title(books, title)

    return JsonResponse({
        "method": "linear_search",
        "count": len(found),
        "items": [book_to_dict(b) for b in found]
    })


def indexed_search_books(request):
    title = request.GET.get("title")
    if not title:
        return JsonResponse({"error": "title query param required"}, status=400)

    books = list(Book.objects.all())
    title_index.build(books)

    ids = title_index.search(title)
    found = Book.objects.filter(id__in=ids)

    return JsonResponse({
        "method": "hash_index",
        "count": len(found),
        "items": [book_to_dict(b) for b in found]
    })


def filter_by_year(request):
    year_from = request.GET.get("from")
    year_to = request.GET.get("to")

    if not year_from or not year_to:
        return JsonResponse(
            {"error": "from and to query params required"},
            status=400
        )

    qs = Book.objects.filter(
        year__gte=int(year_from),
        year__lte=int(year_to)
    )

    return JsonResponse({
        "filter": "year_range",
        "count": qs.count(),
        "items": [book_to_dict(b) for b in qs]
    })


def filter_by_genre(request):
    genre = request.GET.get("genre")

    if not genre:
        return JsonResponse(
            {"error": "genre query param required"},
            status=400
        )

    qs = Book.objects.filter(genre__iexact=genre)

    return JsonResponse({
        "filter": "genre",
        "count": qs.count(),
        "items": [book_to_dict(b) for b in qs]
    })


def filter_by_pages(request):
    min_pages = request.GET.get("min")
    max_pages = request.GET.get("max")

    if not min_pages or not max_pages:
        return JsonResponse(
            {"error": "min and max query params required"},
            status=400
        )

    qs = Book.objects.filter(
        pages__gte=int(min_pages),
        pages__lte=int(max_pages)
    )

    return JsonResponse({
        "filter": "pages_range",
        "count": qs.count(),
        "items": [book_to_dict(b) for b in qs]
    })


def _validate_sort_param(request):
    by = request.GET.get("by")
    if by not in {"title", "year", "pages"}:
        return None, JsonResponse(
            {"error": "by must be one of: title, year, pages"},
            status=400
        )
    return by, None


def bubble_sort_books(request):
    by, error = _validate_sort_param(request)
    if error:
        return error

    books = list(Book.objects.all())
    key_func = lambda b: getattr(b, by)

    sorted_books = bubble_sort(books, key_func)

    return JsonResponse({
        "algorithm": "bubble_sort",
        "complexity": "O(n^2)",
        "sorted_by": by,
        "count": len(sorted_books),
        "items": [book_to_dict(b) for b in sorted_books]
    })


def merge_sort_books(request):
    by, error = _validate_sort_param(request)
    if error:
        return error

    books = list(Book.objects.all())
    key_func = lambda b: getattr(b, by)

    sorted_books = merge_sort(books, key_func)

    return JsonResponse({
        "algorithm": "merge_sort",
        "complexity": "O(n log n)",
        "sorted_by": by,
        "count": len(sorted_books),
        "items": [book_to_dict(b) for b in sorted_books]
    })


def quick_sort_books(request):
    by, error = _validate_sort_param(request)
    if error:
        return error

    books = list(Book.objects.all())
    key_func = lambda b: getattr(b, by)

    sorted_books = quick_sort(books, key_func)

    return JsonResponse({
        "algorithm": "quick_sort",
        "complexity": "O(n log n) average, O(n^2) worst",
        "sorted_by": by,
        "count": len(sorted_books),
        "items": [book_to_dict(b) for b in sorted_books]
    })


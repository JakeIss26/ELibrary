from django.core.management.base import BaseCommand
from library.models import Book
import random

class Command(BaseCommand):
    help = "Seed database with diverse books"

    def handle(self, *args, **kwargs):
        Book.objects.all().delete()

        programming_books = [
            "Clean Code",
            "Clean Architecture",
            "Design Patterns",
            "The Pragmatic Programmer",
            "Introduction to Algorithms",
            "Effective Java",
            "Refactoring",
            "Algorithms Unlocked",
        ]

        other_titles = [
            # Fiction
            "1984",
            "Brave New World",
            "The Hobbit",
            "The Lord of the Rings",
            "Dune",
            "Fahrenheit 451",
            "To Kill a Mockingbird",
            "The Catcher in the Rye",

            # Science
            "A Brief History of Time",
            "The Selfish Gene",
            "The Origin of Species",
            "Cosmos",
            "The Elegant Universe",

            # Business
            "The Lean Startup",
            "Zero to One",
            "Atomic Habits",
            "Thinking, Fast and Slow",
            "Rich Dad Poor Dad",

            # History
            "Sapiens",
            "Guns, Germs, and Steel",
            "The Silk Roads",
            "The Lessons of History",
        ]

        programming_authors = [
            "Robert C. Martin",
            "Erich Gamma",
            "Thomas H. Cormen",
            "Andrew Hunt",
            "Joshua Bloch",
        ]

        other_authors = [
            "George Orwell",
            "J. R. R. Tolkien",
            "Frank Herbert",
            "Yuval Noah Harari",
            "Stephen Hawking",
            "Richard Dawkins",
            "Jared Diamond",
            "Daniel Kahneman",
            "James Clear",
            "Peter Thiel",
        ]

        genres = [
            "Programming",
            "Fiction",
            "Science",
            "Business",
            "History",
        ]

        books = []

        for _ in range(30):
            books.append(Book(
                title=random.choice(programming_books),
                author=random.choice(programming_authors),
                year=random.randint(1995, 2023),
                genre="Programming",
                pages=random.randint(250, 1200),
            ))

        for _ in range(170):
            genre = random.choice(genres[1:])
            books.append(Book(
                title=random.choice(other_titles),
                author=random.choice(other_authors),
                year=random.randint(1950, 2023),
                genre=genre,
                pages=random.randint(120, 900),
            ))

        Book.objects.bulk_create(books)

        self.stdout.write(
            self.style.SUCCESS(f"Inserted {len(books)} books (diverse dataset)")
        )

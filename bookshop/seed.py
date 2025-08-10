import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookshop.settings')
django.setup()

from django.contrib.auth.models import User
from bookapp.models import Book, Publisher, Shop, Employee, CustomerProfile

def run():
    Book.objects.all().delete()
    Publisher.objects.all().delete()
    Shop.objects.all().delete()
    Employee.objects.all().delete()
    User.objects.exclude(is_superuser=True).delete()
    CustomerProfile.objects.all().delete()

    publisher = Publisher.objects.create(
        name="Nakladatelství XYZ",
        country="Česká republika",
        founded=1995
    )

    shop = Shop.objects.create(
        name="Knihkupectví Praha",
        address="Národní 12",
        city="Praha"
    )

    Employee.objects.create(
        shop=shop,
        first_name="Petr",
        last_name="Novák",
        position="Vedoucí prodejny"
    )
    Employee.objects.create(
        shop=shop,
        first_name="Jana",
        last_name="Malá",
        position="Prodavačka"
    )

    book1 = Book.objects.create(name="Python pro začátečníky", price=499)
    book2 = Book.objects.create(name="Django v praxi", price=599)
    book3 = Book.objects.create(name="Umělá inteligence", price=799)

    user = User.objects.create_user(username="testuser", password="12345")
    profile = CustomerProfile.objects.create(user=user)
    profile.favorite_books.add(book1, book3)

    print("Seed dat byl úspěšně vytvořen.")

if __name__ == "__main__":
    run()

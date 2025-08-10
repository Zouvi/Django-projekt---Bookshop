import pytest
from django.test import Client
from bookapp.models import Book

# Create your tests here.
@pytest.fixture
def client():
    # Vytvoří testovacího klienta, který simuluje HTTP požadavky na server.
    return Client()

@pytest.fixture
def allbooks():
    # Fixtura, která vytvoří dvě testovací knihy v databázi před spuštěním testu
    # a vrátí je jako seznam.
    book_1 = Book.objects.create(name = "Prvni kniha", price = 100)
    book_2 = Book.objects.create(name = "Druha kniha", price = 200)
    return [book_1, book_2]

@pytest.fixture
def delete_book():
    # Fixtura, která vytvoří knihu pro test mazání.
    book_1 = Book.objects.create(name = "Třetí kniha", price = 100)
    return book_1

@pytest.mark.django_db
def test_book_creation(client):
    # Testuje vytvoření nové knihy přes POST požadavek na úvodní stránku.
    # @pytest.mark.django_db zajišťuje, že pro test bude použita databáze.
    name = "Testovací kniha"
    price = 99
    # Odeslání POST požadavku s daty formuláře
    response = client.post(
        '/',
        {"book_name": name, "book_price": price},
    )
    # Kontroluje, že odpověď má status kód 302 (přesměrování),
    # což znamená, že kniha byla úspěšně přidána.
    assert response.status_code == 302
    # Získání nově vytvořené knihy z databáze a ověření jejích hodnot.
    book = Book.objects.get(name=name)
    assert book.name == name
    assert book.price == price
        

@pytest.mark.django_db
def test_book_list(client, allbooks):
    # Testuje zobrazení seznamu všech knih.
    # Fixtura 'allbooks' vytvoří knihy v databázi před spuštěním testu.
    response = client.get("/allbooks")
    # Kontroluje, že odpověď má status kód 200 (OK).
    assert response.status_code == 200
    # Ověřuje, že počet knih v kontextu odpovědi se rovná počtu knih z fixtury.
    assert len(response.context["books"]) == len(allbooks)
    # Kontroluje, zda se data vrácená z databáze shodují s daty fixtury.
    for prod_resp, prod in zip(response.context["books"], allbooks):
        assert prod_resp.name == prod.name
        assert prod_resp.price == prod.price


@pytest.mark.django_db
def test_book_delete(client, delete_book):
    # Testuje, zda je kniha po odeslání DELETE požadavku smazána.
    # Fixtura 'delete_book' vytvoří knihu určenou ke smazání.
    # Odeslání POST požadavku pro smazání knihy.
    response = client.post(f"/delete/{delete_book.pk}")
    # Kontroluje, že odpověď má status kód 302 (přesměrování).
    assert response.status_code == 302
    # Ověřuje, že kniha již neexistuje v databázi, pomocí výjimky Book.DoesNotExist.
    with pytest.raises(Book.DoesNotExist):
        Book.objects.get(name = 'Třetí kniha')

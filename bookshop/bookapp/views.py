from django.shortcuts import render, get_object_or_404, redirect
from .models import Book, UserProfile, Shop
from django.http import HttpResponseRedirect
from .forms import BookForm
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required

# Create your views here.
def index(request):
    # Tento pohled zobrazuje úvodní stránku a formulář pro přidání nové knihy.
    if request.method == 'POST':
        # Pokud je požadavek typu POST, zpracuje data z formuláře.
        form = BookForm(request.POST)

        if form.is_valid():
            # Ověří, zda jsou data z formuláře platná.
            book = Book(
                name = form.cleaned_data['book_name'],
                price = form.cleaned_data['book_price'],
            )
            book.save() # Uloží novou knihu do databáze.
            return HttpResponseRedirect('/allbooks') # Přesměruje na stránku se všemi knihami.
    else:
        # Pokud je požadavek typu GET, vytvoří prázdný formulář.
        form = BookForm()

    return render(request, 'bookapp/index.html', {
        'bookForm': form,
    })


def all_books(request):
    # Tento pohled zobrazuje seznam všech knih a formulář pro jejich přiřazení k obchodu.
    
    # Nová funkcionalita pro přiřazování knih do obchodů
    if request.method == 'POST' and 'shop_id' in request.POST:
        # Zpracovává POST požadavek, pokud byl odeslán formulář pro přiřazení knih.
        shop_id = request.POST.get('shop_id')
        selected_book_ids = request.POST.getlist('book_ids')
        shop = get_object_or_404(Shop, id=shop_id) # Najde obchod podle ID.
        
        for book_id in selected_book_ids:
            book = get_object_or_404(Book, id=book_id) # Najde knihu podle ID.
            shop.books.add(book) # Přiřadí knihu k obchodu.
        
        # Přesměrování na správnou stránku obchodu po úspěšném přidání
        if shop.shop_name == 'xyluxor':
            return redirect('xyluxor-books-url')
        elif shop.shop_name == 'xydobro':
            return redirect('xydobro-books-url')
        return redirect('all-books-url')

    books = Book.objects.all() # Získání všech knih z databáze
    
    # Získání všech obchodů pro zobrazení ve formuláři
    shops = Shop.objects.all()

    user_profile = None
    if request.user.is_authenticated:
        # Pokud je uživatel přihlášen, získá nebo vytvoří jeho profil.
        user_profile, created = UserProfile.objects.get_or_create(user=request.user)

    return render(request, 'bookapp/allbooks.html', {
        'books': books,
        'user_profile': user_profile,
        'shops': shops,
    })


def delete_book(request, book_id):
    # Pohled pro smazání konkrétní knihy.
    book = get_object_or_404(Book, id=book_id) # Najde knihu podle ID, jinak vrátí 404.
    book.delete() # Smaže knihu z databáze.
    return HttpResponseRedirect('/allbooks') # Přesměruje zpět na seznam knih.


def edit_book(request, book_id):
    # Pohled pro úpravu existující knihy.
    book = get_object_or_404(Book, id=book_id) # Najde knihu podle ID.

    if request.method == 'POST':
        # Zpracovává data z formuláře pro úpravu knihy.
        book.name = request.POST['book-name']
        book.price = request.POST['book-price']
        book.save() # Uloží změny.
        return HttpResponseRedirect('/allbooks') # Přesměruje na seznam knih.


    return render(request, 'bookapp/editbook.html', {
        'book': book,
    })


def login(request):
    # Pohled pro přihlašování uživatelů.
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST) # Vytvoří formulář s daty z POST požadavku.
        if form.is_valid():
            # Ověří platnost dat a pokusí se přihlásit uživatele.
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                auth_login(request, user) # Přihlásí uživatele.
                return redirect('home_page') # Přesměruje na úvodní stránku.
    else:
        # Pro GET požadavek vytvoří prázdný formulář.
        form = AuthenticationForm()

    return render(request, 'bookapp/login.html', {'form': form})


@login_required
def favorites(request):
    # Pohled pro zobrazení a správu oblíbených knih přihlášeného uživatele.
    # Dekorátor @login_required zajistí, že pohled je dostupný jen pro přihlášené uživatele.
    
    # Získání nebo vytvoření profilu pro přihlášeného uživatele
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        # Pokud je to POST požadavek, přidá knihu do oblíbených.
        book_id = request.POST.get('book_id')
        book = get_object_or_404(Book, id=book_id)
        user_profile.favorite_books.add(book)
        return redirect('favorites-page') # Přesměrování zpět na stránku oblíbených

    # Získání oblíbených knih
    favorite_books = user_profile.favorite_books.all()

    return render(request, 'bookapp/favorites.html', {
        'favorite_books': favorite_books
    })

def xyluxor_books(request):
    # Pohled pro zobrazení knih obchodu "xyluxor".
    try:
        xyluxor_shop = Shop.objects.get(shop_name="xyluxor") # Najde obchod podle názvu.
        books = xyluxor_shop.books.all() # Získá všechny knihy přiřazené k tomuto obchodu.
    except Shop.DoesNotExist:
        books = []
    
    return render(request, 'bookapp/xyluxor.html', {'books': books})

def xydobro_books(request):
    # Pohled pro zobrazení knih obchodu "xydobro".
    try:
        xydobro_shop = Shop.objects.get(shop_name="xydobro")
        books = xydobro_shop.books.all()
    except Shop.DoesNotExist:
        books = []
        
    return render(request, 'bookapp/xydobro.html', {'books': books})

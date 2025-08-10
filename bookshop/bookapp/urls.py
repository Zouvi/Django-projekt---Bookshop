from django.urls import path
from . import views

urlpatterns = [
    # Cesta pro úvodní stránku.
    path('', views.index, name='home_page'),
    # Cesta pro zobrazení a správu všech knih.
    path('allbooks', views.all_books, name='all-books-url'),
    # Cesta pro smazání knihy, 'int:book_id' dynamicky zachytí ID knihy.
    path('delete/<int:book_id>', views.delete_book, name='delete-book'),
    # Cesta pro úpravu knihy, 'int:book_id' dynamicky zachytí ID knihy.
    path('edit/<int:book_id>', views.edit_book, name='edit-book'),
    # Cesta pro přihlášení uživatele.
    path('login', views.login, name='login'),
    # Cesta pro zobrazení oblíbených knih přihlášeného uživatele.
    path('favorites', views.favorites, name='favorites-page'),
    # Cesta pro zobrazení knih v obchodě Xyluxor.
    path('xyluxor', views.xyluxor_books, name='xyluxor-books-url'),
    # Cesta pro zobrazení knih v obchodě Xydobro.
    path('xydobro', views.xydobro_books, name='xydobro-books-url'), 
]

from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Cesta pro přístup do administrace Django, kde můžeš spravovat modely.
    path('admin/', admin.site.urls),
    
    # Zahrnuje URL cesty z aplikace 'bookapp', které jsou definované v souboru bookapp/urls.py.
    # To umožňuje, aby se URL adresa aplikace 'bookapp' začala od kořenové cesty.
    path('', include('bookapp.urls')),
    
    # Cesta pro odhlášení uživatele.
    # Používá vestavěný pohled Django pro odhlášení a po odhlášení přesměruje na stránku '/login'.
    path('logout/', auth_views.LogoutView.as_view(next_page='/login'), name='logout'),
]

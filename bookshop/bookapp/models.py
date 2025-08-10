from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.models import User

# Create your models here.
class Book(models.Model):
    # Model pro uložení informací o knize.
    name = models.CharField(max_length=255) # Název knihy.
    price = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10000)]) # Cena knihy s validátory, které zajistí, že cena je v rozmezí 1 až 10000.

    def __str__(self):
        # Vrací název knihy, což je užitečné pro zobrazení v administraci.
        return self.name


class Publishing_house(models.Model):
    # Model pro nakladatelství.
    shop_name = models.CharField(max_length=255) # Název nakladatelství.


# Model, který navazuje na vestavěného uživatele a drží jeho oblíbené knihy
class UserProfile(models.Model):
    # Tento model rozšiřuje vestavěný model User a ukládá data specifická pro uživatele (např. oblíbené knihy).
    # OneToOneField zajistí, že každý uživatel má jen jeden profil
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # ManyToManyField naváže na model Book, což umožňuje uživateli mít více oblíbených knih.
    favorite_books = models.ManyToManyField(Book)

    def __str__(self):
        # Vrací uživatelské jméno, což je užitečné pro identifikaci profilu v administraci.
        return self.user.username


class Staff(models.Model):
    # Model pro zaměstnance.
    position = models.CharField(max_length=255) # Pozice zaměstnance.


class Shop(models.Model):
    # Model pro obchody.
    shop_name = models.CharField(max_length=255) # Název obchodu.
    staff = models.OneToOneField(User, on_delete=models.CASCADE) # OneToOneField, který přiřadí jednoho uživatele jako zaměstnance obchodu.
    books = models.ManyToManyField(Book, related_name='shops') # ManyToManyField, který přiřazuje knihy k obchodu. related_name='shops' umožňuje přístup k obchodům z instance knihy.

    def __str__(self):
        # Vrací název obchodu, což usnadňuje identifikaci v administraci.
        return self.shop_name



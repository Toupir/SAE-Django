from django.contrib import admin
from .models import Categorie, Produit, Client, Commande, LigneCommande


class LigneCommandeInline(admin.TabularInline):
    model = LigneCommande
    extra = 1


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ('id_categorie', 'nom')


@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ('id_produit', 'nom', 'marque', 'prix', 'id_categorie')
    list_filter = ('id_categorie',)


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('pk', 'nom', 'prenom', 'date_inscription')


@admin.register(Commande)
class CommandeAdmin(admin.ModelAdmin):
    list_display = ('pk', 'client', 'date')
    inlines = [LigneCommandeInline]


@admin.register(LigneCommande)
class LigneCommandeAdmin(admin.ModelAdmin):
    list_display = ('commande', 'produit', 'quantite')

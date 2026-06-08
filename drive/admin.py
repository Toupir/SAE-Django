from django.contrib import admin

from .models import Categorie, Client, Commande, LigneCommande, Produit


admin.site.register(Categorie)
admin.site.register(Produit)
admin.site.register(Client)
admin.site.register(Commande)
admin.site.register(LigneCommande)

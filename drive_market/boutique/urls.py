from django.urls import path
from . import views

app_name = 'boutique'

urlpatterns = [
    # ── Catégories ──────────────────────────────────────────────
    path('categories/',                        views.categorie_list,       name='categorie_list'),
    path('categories/ajouter/',                views.categorie_create,     name='categorie_create'),
    path('categories/<int:pk>/modifier/',      views.categorie_update,     name='categorie_update'),
    path('categories/<int:pk>/supprimer/',     views.categorie_delete,     name='categorie_delete'),

    # ── Produits ────────────────────────────────────────────────
    path('produits/',                          views.produit_list,         name='produit_list'),
    path('produits/ajouter/',                  views.produit_create,       name='produit_create'),
    path('produits/importer/',                 views.produit_import_csv,   name='produit_import_csv'),
    path('produits/<int:pk>/modifier/',        views.produit_update,       name='produit_update'),
    path('produits/<int:pk>/supprimer/',       views.produit_delete,       name='produit_delete'),

    # ── Clients ─────────────────────────────────────────────────
    path('clients/',                           views.client_list,          name='client_list'),
    path('clients/ajouter/',                   views.client_create,        name='client_create'),
    path('clients/<int:pk>/',                  views.client_detail,        name='client_detail'),
    path('clients/<int:pk>/modifier/',         views.client_update,        name='client_update'),
    path('clients/<int:pk>/supprimer/',        views.client_delete,        name='client_delete'),

    # ── Commandes ───────────────────────────────────────────────
    path('commandes/',                         views.commande_list,        name='commande_list'),
    path('commandes/nouvelle/',                views.commande_create,      name='commande_create'),
    path('commandes/<int:pk>/',                views.commande_detail,      name='commande_detail'),
    path('commandes/<int:pk>/modifier/',       views.commande_update,      name='commande_update'),
    path('commandes/<int:pk>/supprimer/',      views.commande_delete,      name='commande_delete'),
    path('commandes/<int:pk>/fiche/',          views.commande_fiche,       name='commande_fiche'),
]
from django.urls import path
from . import views

app_name = 'boutique'

urlpatterns = [

    # ── Catégories ───────────────────────────────────
    path('categories/',                      views.categorie_list,   name='categorie_list'),
    path('categories/nouvelle/',             views.categorie_create, name='categorie_create'),
    path('categories/<int:pk>/',             views.categorie_detail, name='categorie_detail'),
    path('categories/<int:pk>/modifier/',    views.categorie_update, name='categorie_update'),
    path('categories/<int:pk>/suppr/',       views.categorie_delete, name='categorie_delete'),

    # ── Produits ─────────────────────────────────────
    path('produits/',                        views.produit_list,   name='produit_list'),
    path('produits/nouveau/',                views.produit_create, name='produit_create'),
    path('produits/import/',                 views.produit_import, name='produit_import'),
    path('produits/<int:pk>/',               views.produit_detail, name='produit_detail'),
    path('produits/<int:pk>/modifier/',      views.produit_update, name='produit_update'),
    path('produits/<int:pk>/suppr/',         views.produit_delete, name='produit_delete'),

    # ── Clients ──────────────────────────────────────
    path('clients/',                         views.client_list,   name='client_list'),
    path('clients/nouveau/',                 views.client_create, name='client_create'),
    path('clients/<int:pk>/',                views.client_detail, name='client_detail'),
    path('clients/<int:pk>/modifier/',       views.client_update, name='client_update'),
    path('clients/<int:pk>/suppr/',          views.client_delete, name='client_delete'),

    # ── Commandes ────────────────────────────────────
    path('commandes/',                       views.commande_list,   name='commande_list'),
    path('commandes/nouvelle/',              views.commande_create, name='commande_create'),
    path('commandes/<int:pk>/',              views.commande_detail, name='commande_detail'),
    path('commandes/<int:pk>/modifier/',     views.commande_update, name='commande_update'),
    path('commandes/<int:pk>/suppr/',        views.commande_delete, name='commande_delete'),
    path('commandes/<int:pk>/fiche/',        views.commande_fiche,  name='commande_fiche'),
]

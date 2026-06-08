from django.urls import path

from . import views

app_name = 'drive'

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('categories/', views.liste_categories, name='liste_categories'),
    path('categories/ajouter/', views.ajouter_categorie, name='ajouter_categorie'),
    path('categories/modifier/<int:id>/', views.modifier_categorie, name='modifier_categorie'),
    path('categories/supprimer/<int:id>/', views.supprimer_categorie, name='supprimer_categorie'),
    path('produits/', views.liste_produits, name='liste_produits'),
    path('clients/', views.liste_clients, name='liste_clients'),
    path('commandes/', views.liste_commandes, name='liste_commandes'),
]

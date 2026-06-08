from django.shortcuts import get_object_or_404, redirect, render

from .forms import CategorieForm
from .models import Categorie, Client, Commande, Produit


def accueil(request):
    return render(request, 'drive/accueil.html')


def liste_categories(request):
    categories = Categorie.objects.all().order_by('nom')
    return render(request, 'drive/liste_categories.html', {'categories': categories})


def ajouter_categorie(request):
    if request.method == 'POST':
        form = CategorieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('drive:liste_categories')
    else:
        form = CategorieForm()

    return render(request, 'drive/formulaire.html', {
        'form': form,
        'titre': 'Ajouter une catégorie',
    })


def modifier_categorie(request, id):
    categorie = get_object_or_404(Categorie, id=id)

    if request.method == 'POST':
        form = CategorieForm(request.POST, instance=categorie)
        if form.is_valid():
            form.save()
            return redirect('drive:liste_categories')
    else:
        form = CategorieForm(instance=categorie)

    return render(request, 'drive/formulaire.html', {
        'form': form,
        'titre': 'Modifier une catégorie',
    })


def supprimer_categorie(request, id):
    categorie = get_object_or_404(Categorie, id=id)

    if request.method == 'POST':
        categorie.delete()
        return redirect('drive:liste_categories')

    return render(request, 'drive/supprimer.html', {
        'objet': categorie,
        'titre': 'Supprimer une catégorie',
    })


def liste_produits(request):
    produits = Produit.objects.select_related('categorie').all().order_by('nom')
    return render(request, 'drive/liste_produits.html', {'produits': produits})


def liste_clients(request):
    clients = Client.objects.all().order_by('nom', 'prenom')
    return render(request, 'drive/liste_clients.html', {'clients': clients})


def liste_commandes(request):
    commandes = Commande.objects.select_related('client').all().order_by('-date')
    return render(request, 'drive/liste_commandes.html', {'commandes': commandes})

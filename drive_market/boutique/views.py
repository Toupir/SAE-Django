import csv
import io
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db import transaction

from .models import Categorie, Produit, Client, Commande, LigneCommande
from .forms import CategorieForm, ProduitForm, ProduitImportForm, ClientForm, CommandeForm, LigneCommandeFormSet



def accueil(request):
    stats = {
        'nb_categories': Categorie.objects.count(),
        'nb_produits': Produit.objects.count(),
        'nb_clients': Client.objects.count(),
        'nb_commandes': Commande.objects.count(),
    }
    produits_recents = Produit.objects.select_related('categorie').order_by('-id')[:6]
    return render(request, 'boutique/accueil.html', {
        'stats': stats,
        'produits_recents': produits_recents,
    })


def categorie_list(request):
    categories = Categorie.objects.all()
    return render(request, 'boutique/categorie_list.html', {'categories': categories})


def categorie_detail(request, pk):
    categorie = get_object_or_404(Categorie, pk=pk)
    produits = categorie.produits.all()
    return render(request, 'boutique/categorie_detail.html', {
        'categorie': categorie,
        'produits': produits,
    })


def categorie_create(request):
    form = CategorieForm(request.POST or None)
    if form.is_valid():
        cat = form.save()
        messages.success(request, f"Catégorie « {cat} » créée avec succès.")
        return redirect('boutique:categorie_list')
    return render(request, 'boutique/categorie_form.html', {'form': form, 'title': 'Nouvelle catégorie'})


def categorie_update(request, pk):
    categorie = get_object_or_404(Categorie, pk=pk)
    form = CategorieForm(request.POST or None, instance=categorie)
    if form.is_valid():
        form.save()
        messages.success(request, f"Catégorie « {categorie} » mise à jour.")
        return redirect('boutique:categorie_list')
    return render(request, 'boutique/categorie_form.html', {'form': form, 'title': 'Modifier la catégorie'})


def categorie_delete(request, pk):
    categorie = get_object_or_404(Categorie, pk=pk)
    if request.method == 'POST':
        nom = str(categorie)
        categorie.delete()
        messages.warning(request, f"Catégorie « {nom} » supprimée.")
        return redirect('boutique:categorie_list')
    return render(request, 'boutique/confirm_delete.html', {
        'objet': categorie, 'type': 'la catégorie', 'cancel_url': 'boutique:categorie_list',
    })


def produit_list(request):
    produits = Produit.objects.select_related('categorie').all()
    categories = Categorie.objects.all()
    cat_filtre = request.GET.get('categorie')
    if cat_filtre:
        produits = produits.filter(categorie__pk=cat_filtre)
    return render(request, 'boutique/produit_list.html', {
        'produits': produits, 'categories': categories, 'cat_filtre': cat_filtre,
    })


def produit_detail(request, pk):
    produit = get_object_or_404(Produit.objects.select_related('categorie'), pk=pk)
    return render(request, 'boutique/produit_detail.html', {'produit': produit})


def produit_create(request):
    form = ProduitForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        produit = form.save()
        messages.success(request, f"Produit « {produit.nom} » créé avec succès.")
        return redirect('boutique:produit_list')
    return render(request, 'boutique/produit_form.html', {'form': form, 'title': 'Nouveau produit'})


def produit_update(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    form = ProduitForm(request.POST or None, request.FILES or None, instance=produit)
    if form.is_valid():
        form.save()
        messages.success(request, f"Produit « {produit.nom} » mis à jour.")
        return redirect('boutique:produit_list')
    return render(request, 'boutique/produit_form.html', {
        'form': form, 'title': 'Modifier le produit', 'produit': produit,
    })


def produit_delete(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        nom = produit.nom
        produit.delete()
        messages.warning(request, f"Produit « {nom} » supprimé.")
        return redirect('boutique:produit_list')
    return render(request, 'boutique/confirm_delete.html', {
        'objet': produit, 'type': 'le produit', 'cancel_url': 'boutique:produit_list',
    })


def produit_import(request):
    form = ProduitImportForm(request.POST or None, request.FILES or None)
    erreurs = []
    nb_ok = 0

    if request.method == 'POST' and form.is_valid():
        fichier = request.FILES['fichier_csv']
        decoded = fichier.read().decode('utf-8')
        reader = csv.DictReader(io.StringIO(decoded))

        for i, row in enumerate(reader, start=2):
            try:
                nom_cat = row.get('categorie_nom', '').strip()
                categorie = None
                if nom_cat:
                    categorie, _ = Categorie.objects.get_or_create(nom=nom_cat)
                Produit.objects.create(
                    nom=row['nom'].strip(),
                    marque=row.get('marque', '').strip(),
                    prix=row['prix'].strip(),
                    date_peremption=row.get('date_peremption', '').strip() or None,
                    categorie=categorie,
                )
                nb_ok += 1
            except Exception as e:
                erreurs.append(f"Ligne {i} : {e}")

        if nb_ok:
            messages.success(request, f"{nb_ok} produit(s) importé(s) avec succès.")
        if erreurs:
            messages.warning(request, f"{len(erreurs)} ligne(s) ignorée(s).")
        if not erreurs:
            return redirect('boutique:produit_list')

    return render(request, 'boutique/produit_import.html', {'form': form, 'erreurs': erreurs})


def client_list(request):
    clients = Client.objects.all()
    return render(request, 'boutique/client_list.html', {'clients': clients})


def client_detail(request, pk):
    client = get_object_or_404(Client, pk=pk)
    commandes = client.commandes.prefetch_related('lignes__produit').all()
    return render(request, 'boutique/client_detail.html', {
        'client': client, 'commandes': commandes,
    })


def client_create(request):
    form = ClientForm(request.POST or None)
    if form.is_valid():
        client = form.save()
        messages.success(request, f"Client « {client} » créé avec succès.")
        return redirect('boutique:client_list')
    return render(request, 'boutique/client_form.html', {'form': form, 'title': 'Nouveau client'})


def client_update(request, pk):
    client = get_object_or_404(Client, pk=pk)
    form = ClientForm(request.POST or None, instance=client)
    if form.is_valid():
        form.save()
        messages.success(request, f"Client « {client} » mis à jour.")
        return redirect('boutique:client_list')
    return render(request, 'boutique/client_form.html', {'form': form, 'title': 'Modifier le client'})


def client_delete(request, pk):
    client = get_object_or_404(Client, pk=pk)
    if request.method == 'POST':
        nom = str(client)
        client.delete()
        messages.warning(request, f"Client « {nom} » supprimé.")
        return redirect('boutique:client_list')
    return render(request, 'boutique/confirm_delete.html', {
        'objet': client, 'type': 'le client', 'cancel_url': 'boutique:client_list',
    })


def commande_list(request):
    commandes = Commande.objects.select_related('client').prefetch_related('lignes__produit').all()
    return render(request, 'boutique/commande_list.html', {'commandes': commandes})


def commande_detail(request, pk):
    commande = get_object_or_404(
        Commande.objects.select_related('client').prefetch_related('lignes__produit'), pk=pk
    )
    return render(request, 'boutique/commande_detail.html', {'commande': commande})


def commande_create(request):
    form = CommandeForm(request.POST or None)
    formset = LigneCommandeFormSet(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        with transaction.atomic():
            commande = form.save()
            formset = LigneCommandeFormSet(request.POST, instance=commande)
            if formset.is_valid():
                formset.save()
                messages.success(request, f"Commande #{commande.pk} créée.")
                return redirect('boutique:commande_detail', pk=commande.pk)

    return render(request, 'boutique/commande_form.html', {
        'form': form, 'formset': formset, 'title': 'Nouvelle commande',
    })


def commande_update(request, pk):
    commande = get_object_or_404(Commande, pk=pk)
    form = CommandeForm(request.POST or None, instance=commande)
    formset = LigneCommandeFormSet(request.POST or None, instance=commande)

    if request.method == 'POST' and form.is_valid() and formset.is_valid():
        with transaction.atomic():
            form.save()
            formset.save()
        messages.success(request, f"Commande #{commande.pk} mise à jour.")
        return redirect('boutique:commande_detail', pk=commande.pk)

    return render(request, 'boutique/commande_form.html', {
        'form': form, 'formset': formset, 'title': f'Modifier commande #{commande.pk}',
    })


def commande_delete(request, pk):
    commande = get_object_or_404(Commande, pk=pk)
    if request.method == 'POST':
        commande.delete()
        messages.warning(request, "Commande supprimée.")
        return redirect('boutique:commande_list')
    return render(request, 'boutique/confirm_delete.html', {
        'objet': commande, 'type': 'la commande', 'cancel_url': 'boutique:commande_list',
    })

def ligne_detail(request, pk):
    ligne = get_object_or_404(LigneCommande.objects.select_related('commande__client', 'produit'), pk=pk)
    return render(request, 'boutique/ligne_detail.html', {'ligne': ligne})

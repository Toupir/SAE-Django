import csv
import io
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db import transaction
from .models import Categorie, Produit, Client, Commande, LigneCommande
from .forms import (
    CategorieForm, ProduitForm, ImportCSVForm,
    ClientForm, CommandeForm, LigneCommandeFormSet,
)


# ════════════════════════════════════════
#            CRUD CATÉGORIES
# ════════════════════════════════════════

def categorie_list(request):
    categories = Categorie.objects.all().order_by('nom')
    return render(request, 'boutique/categorie/list.html', {'categories': categories})


def categorie_create(request):
    form = CategorieForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Catégorie créée avec succès !')
        return redirect('categorie_list')
    return render(request, 'boutique/categorie/form.html', {
        'form': form, 'titre': 'Ajouter une catégorie', 'bouton': 'Créer'
    })


def categorie_update(request, pk):
    categorie = get_object_or_404(Categorie, pk=pk)
    form = CategorieForm(request.POST or None, instance=categorie)
    if form.is_valid():
        form.save()
        messages.success(request, 'Catégorie modifiée avec succès !')
        return redirect('categorie_list')
    return render(request, 'boutique/categorie/form.html', {
        'form': form, 'titre': 'Modifier la catégorie', 'bouton': 'Enregistrer'
    })


def categorie_delete(request, pk):
    categorie = get_object_or_404(Categorie, pk=pk)
    if request.method == 'POST':
        categorie.delete()
        messages.success(request, 'Catégorie supprimée.')
        return redirect('categorie_list')
    return render(request, 'boutique/categorie/confirm_delete.html', {'categorie': categorie})


# ════════════════════════════════════════
#             CRUD PRODUITS
# ════════════════════════════════════════

def produit_list(request):
    produits = Produit.objects.select_related('id_categorie').all().order_by('nom')
    return render(request, 'boutique/produit/list.html', {'produits': produits})


def produit_create(request):
    form = ProduitForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Produit créé avec succès !')
        return redirect('produit_list')
    return render(request, 'boutique/produit/form.html', {
        'form': form, 'titre': 'Ajouter un produit', 'bouton': 'Créer'
    })


def produit_update(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    form = ProduitForm(request.POST or None, request.FILES or None, instance=produit)
    if form.is_valid():
        form.save()
        messages.success(request, 'Produit modifié avec succès !')
        return redirect('produit_list')
    return render(request, 'boutique/produit/form.html', {
        'form': form, 'titre': 'Modifier le produit',
        'bouton': 'Enregistrer', 'produit': produit
    })


def produit_delete(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        produit.delete()
        messages.success(request, 'Produit supprimé.')
        return redirect('produit_list')
    return render(request, 'boutique/produit/confirm_delete.html', {'produit': produit})


def produit_import_csv(request):
    """
    Import CSV — colonnes attendues :
    nom, date_peremption (YYYY-MM-DD), marque, prix, id_categorie
    """
    form = ImportCSVForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        fichier = request.FILES['fichier_csv']
        decoded = fichier.read().decode('utf-8')
        reader = csv.DictReader(io.StringIO(decoded))
        nb_importes = 0
        erreurs = []

        for i, row in enumerate(reader, start=2):
            try:
                categorie = Categorie.objects.get(pk=int(row['id_categorie']))
                Produit.objects.create(
                    nom=row['nom'],
                    date_peremption=row['date_peremption'] or None,
                    marque=row.get('marque', ''),
                    prix=float(row['prix']),
                    id_categorie=categorie,
                )
                nb_importes += 1
            except Categorie.DoesNotExist:
                erreurs.append(f"Ligne {i} : catégorie id={row['id_categorie']} introuvable.")
            except Exception as e:
                erreurs.append(f"Ligne {i} : {e}")

        if nb_importes:
            messages.success(request, f'{nb_importes} produit(s) importé(s) avec succès !')
        for err in erreurs:
            messages.warning(request, err)
        return redirect('produit_list')

    return render(request, 'boutique/produit/import_csv.html', {'form': form})


# ════════════════════════════════════════
#             CRUD CLIENTS
# ════════════════════════════════════════

def client_list(request):
    clients = Client.objects.all()
    return render(request, 'boutique/categorie/list.html', {'clients': clients})


def client_detail(request, pk):
    client = get_object_or_404(Client, pk=pk)
    commandes = client.commandes.prefetch_related('lignes__produit').all()
    return render(request, 'boutique/client/detail.html', {
        'client': client, 'commandes': commandes
    })


def client_create(request):
    form = ClientForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Client créé avec succès !')
        return redirect('client_list')
    return render(request, 'boutique/client/client_xform.html', {
        'form': form, 'titre': 'Ajouter un client', 'bouton': 'Créer'
    })


def client_update(request, pk):
    client = get_object_or_404(Client, pk=pk)
    form = ClientForm(request.POST or None, instance=client)
    if form.is_valid():
        form.save()
        messages.success(request, 'Client modifié avec succès !')
        return redirect('client_list')
    return render(request, 'boutique/client/form.html', {
        'form': form, 'titre': 'Modifier le client', 'bouton': 'Enregistrer'
    })


def client_delete(request, pk):
    client = get_object_or_404(Client, pk=pk)
    if request.method == 'POST':
        client.delete()
        messages.success(request, 'Client supprimé.')
        return redirect('client_list')
    return render(request, 'boutique/client/confirm_delete.html', {'client': client})


# ════════════════════════════════════════
#           CRUD COMMANDES
# ════════════════════════════════════════

def commande_list(request):
    commandes = Commande.objects.select_related('client').prefetch_related('lignes__produit').all()
    return render(request, 'boutique/commande/list.html', {'commandes': commandes})


def commande_detail(request, pk):
    commande = get_object_or_404(
        Commande.objects.select_related('client').prefetch_related('lignes__produit'),
        pk=pk
    )
    return render(request, 'boutique/commande/detail.html', {'commande': commande})


def commande_create(request):
    form = CommandeForm(request.POST or None)
    formset = LigneCommandeFormSet(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        with transaction.atomic():
            commande = form.save()
            formset = LigneCommandeFormSet(request.POST, instance=commande)
            if formset.is_valid():
                formset.save()
                messages.success(request, f'Commande #{commande.pk} créée !')
                return redirect('commande_detail', pk=commande.pk)
            else:
                raise Exception("Lignes invalides")

    return render(request, 'boutique/commande/form.html', {
        'form': form, 'formset': formset, 'titre': 'Nouvelle commande'
    })


def commande_update(request, pk):
    commande = get_object_or_404(Commande, pk=pk)
    form = CommandeForm(request.POST or None, instance=commande)
    formset = LigneCommandeFormSet(request.POST or None, instance=commande)

    if request.method == 'POST' and form.is_valid() and formset.is_valid():
        with transaction.atomic():
            form.save()
            formset.save()
        messages.success(request, f'Commande #{commande.pk} modifiée !')
        return redirect('commande_detail', pk=commande.pk)

    return render(request, 'boutique/commande/form.html', {
        'form': form, 'formset': formset, 'titre': f'Modifier commande #{commande.pk}'
    })


def commande_delete(request, pk):
    commande = get_object_or_404(Commande, pk=pk)
    if request.method == 'POST':
        commande.delete()
        messages.success(request, 'Commande supprimée.')
        return redirect('commande_list')
    return render(request, 'boutique/commande/confirm_delete.html', {'commande': commande})


def commande_fiche(request, pk):
    commande = get_object_or_404(
        Commande.objects.select_related('client').prefetch_related('lignes__produit'),
        pk=pk
    )
    return render(request, 'boutique/commande/fiche.html', {'commande': commande})

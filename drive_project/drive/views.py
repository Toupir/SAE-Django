import csv
import io
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Categorie, Produit
from .forms import CategorieForm, ProduitForm, ImportCSVForm


# ════════════════════════════════════════
#            CRUD CATÉGORIES
# ════════════════════════════════════════

def categorie_list(request):
    """Liste toutes les catégories"""
    categories = Categorie.objects.all().order_by('nom')
    return render(request, 'drive/categorie/list.html', {'categories': categories})


def categorie_create(request):
    """Créer une nouvelle catégorie"""
    if request.method == 'POST':
        form = CategorieForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Catégorie créée avec succès !')
            return redirect('categorie_list')
    else:
        form = CategorieForm()
    return render(request, 'drive/categorie/form.html', {
        'form': form,
        'titre': 'Ajouter une catégorie',
        'bouton': 'Créer'
    })


def categorie_update(request, pk):
    """Modifier une catégorie existante"""
    categorie = get_object_or_404(Categorie, pk=pk)
    if request.method == 'POST':
        form = CategorieForm(request.POST, instance=categorie)
        if form.is_valid():
            form.save()
            messages.success(request, 'Catégorie modifiée avec succès !')
            return redirect('categorie_list')
    else:
        form = CategorieForm(instance=categorie)
    return render(request, 'drive/categorie/form.html', {
        'form': form,
        'titre': 'Modifier la catégorie',
        'bouton': 'Enregistrer'
    })


def categorie_delete(request, pk):
    """Supprimer une catégorie"""
    categorie = get_object_or_404(Categorie, pk=pk)
    if request.method == 'POST':
        categorie.delete()
        messages.success(request, 'Catégorie supprimée.')
        return redirect('categorie_list')
    return render(request, 'drive/categorie/confirm_delete.html', {
        'categorie': categorie
    })


# ════════════════════════════════════════
#             CRUD PRODUITS
# ════════════════════════════════════════

def produit_list(request):
    """Liste tous les produits"""
    produits = Produit.objects.select_related('id_categorie').all().order_by('nom')
    return render(request, 'drive/produit/list.html', {'produits': produits})


def produit_create(request):
    """Créer un nouveau produit"""
    if request.method == 'POST':
        form = ProduitForm(request.POST, request.FILES)  # request.FILES pour la photo
        if form.is_valid():
            form.save()
            messages.success(request, 'Produit créé avec succès !')
            return redirect('produit_list')
    else:
        form = ProduitForm()
    return render(request, 'drive/produit/form.html', {
        'form': form,
        'titre': 'Ajouter un produit',
        'bouton': 'Créer'
    })


def produit_update(request, pk):
    """Modifier un produit existant"""
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        form = ProduitForm(request.POST, request.FILES, instance=produit)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produit modifié avec succès !')
            return redirect('produit_list')
    else:
        form = ProduitForm(instance=produit)
    return render(request, 'drive/produit/form.html', {
        'form': form,
        'titre': 'Modifier le produit',
        'bouton': 'Enregistrer',
        'produit': produit
    })


def produit_delete(request, pk):
    """Supprimer un produit"""
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        produit.delete()
        messages.success(request, 'Produit supprimé.')
        return redirect('produit_list')
    return render(request, 'drive/produit/confirm_delete.html', {
        'produit': produit
    })


def produit_import_csv(request):
    """
    Importer des produits depuis un fichier CSV.
    Format attendu :
    nom,date_peremption,marque,prix,id_categorie
    """
    if request.method == 'POST':
        form = ImportCSVForm(request.POST, request.FILES)
        if form.is_valid():
            fichier = request.FILES['fichier_csv']
            decoded = fichier.read().decode('utf-8')
            reader = csv.DictReader(io.StringIO(decoded))
            nb_importes = 0
            erreurs = []

            for i, row in enumerate(reader, start=2):  # ligne 2 = après l'en-tête
                try:
                    categorie = Categorie.objects.get(pk=int(row['id_categorie']))
                    Produit.objects.create(
                        nom=row['nom'],
                        date_peremption=row['date_peremption'],  # format YYYY-MM-DD
                        marque=row['marque'],
                        prix=float(row['prix']),
                        id_categorie=categorie,
                    )
                    nb_importes += 1
                except Categorie.DoesNotExist:
                    erreurs.append(f"Ligne {i} : catégorie id={row['id_categorie']} introuvable.")
                except Exception as e:
                    erreurs.append(f"Ligne {i} : {str(e)}")

            if nb_importes:
                messages.success(request, f'{nb_importes} produit(s) importé(s) avec succès !')
            for err in erreurs:
                messages.warning(request, err)

            return redirect('produit_list')
    else:
        form = ImportCSVForm()

    return render(request, 'drive/produit/import_csv.html', {'form': form})
import csv
import io
from django import forms
from django.forms import inlineformset_factory
from .models import Categorie, Produit, Client, Commande, LigneCommande


# ──────────────────────────────────────────
#  Catégorie
# ──────────────────────────────────────────
class CategorieForm(forms.ModelForm):
    class Meta:
        model = Categorie
        fields = ['nom', 'descriptif']


# ──────────────────────────────────────────
#  Produit
# ──────────────────────────────────────────
class ProduitForm(forms.ModelForm):
    class Meta:
        model = Produit
        fields = ['nom', 'date_peremption', 'photo', 'marque', 'prix', 'id_categorie']
        widgets = {
            'date_peremption': forms.DateInput(attrs={'type': 'date'}),
        }


# ──────────────────────────────────────────
#  Import CSV produits
# ──────────────────────────────────────────
class ImportCSVForm(forms.Form):
    fichier_csv = forms.FileField(
        label='Fichier CSV',
        widget=forms.FileInput(attrs={'accept': '.csv'})
    )


# ──────────────────────────────────────────
#  Client
# ──────────────────────────────────────────
class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['nom', 'prenom', 'adresse']


# ──────────────────────────────────────────
#  Commande (en-tête)
# ──────────────────────────────────────────
class CommandeForm(forms.ModelForm):
    class Meta:
        model = Commande
        fields = ['client']


# ──────────────────────────────────────────
#  LigneCommande (une ligne du formset)
# ──────────────────────────────────────────
class LigneCommandeForm(forms.ModelForm):
    class Meta:
        model = LigneCommande
        fields = ['produit', 'quantite']
        widgets = {
            'quantite': forms.NumberInput(attrs={'min': 1}),
        }


# Formset inline : plusieurs lignes rattachées à une commande
LigneCommandeFormSet = inlineformset_factory(
    parent_model=Commande,
    model=LigneCommande,
    form=LigneCommandeForm,
    extra=1,
    can_delete=True,
    min_num=1,
    validate_min=True,
)

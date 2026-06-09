from django import forms
from .models import Categorie, Produit


# ───── Formulaire Catégorie ─────
class CategorieForm(forms.ModelForm):
    class Meta:
        model = Categorie
        fields = ['nom', 'descriptif']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom de la catégorie'
            }),
            'descriptif': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Description...'
            }),
        }


# ───── Formulaire Produit ─────
class ProduitForm(forms.ModelForm):
    class Meta:
        model = Produit
        fields = ['nom', 'date_peremption', 'photo', 'marque', 'prix', 'id_categorie']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom du produit'
            }),
            'date_peremption': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'marque': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Marque'
            }),
            'prix': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01'
            }),
            'id_categorie': forms.Select(attrs={
                'class': 'form-select'
            }),
            'photo': forms.FileInput(attrs={
                'class': 'form-control'
            }),
        }


# ───── Formulaire import CSV ─────
class ImportCSVForm(forms.Form):
    fichier_csv = forms.FileField(
        label='Fichier CSV',
        widget=forms.FileInput(attrs={'class': 'form-control', 'accept': '.csv'})
    )
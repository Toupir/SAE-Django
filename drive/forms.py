from django import forms

from .models import Categorie, Client, Commande, LigneCommande, Produit


class CategorieForm(forms.ModelForm):
    class Meta:
        model = Categorie
        fields = ['nom', 'descriptif']


class ProduitForm(forms.ModelForm):
    class Meta:
        model = Produit
        fields = ['nom', 'date_peremption', 'photo', 'marque', 'prix', 'categorie']
        widgets = {
            'date_peremption': forms.DateInput(attrs={'type': 'date'}),
        }


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['numero_client', 'nom', 'prenom', 'date_inscription', 'adresse']
        widgets = {
            'date_inscription': forms.DateInput(attrs={'type': 'date'}),
        }


class CommandeForm(forms.ModelForm):
    class Meta:
        model = Commande
        fields = ['numero_commande', 'client']


class LigneCommandeForm(forms.ModelForm):
    class Meta:
        model = LigneCommande
        fields = ['commande', 'produit', 'quantite']

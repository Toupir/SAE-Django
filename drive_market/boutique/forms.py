from django import forms
from django.forms import inlineformset_factory
from .models import Categorie, Produit, Client, Commande, LigneCommande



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



class ProduitForm(forms.ModelForm):
    class Meta:
        model = Produit
        fields = ['nom', 'marque', 'prix', 'date_peremption', 'photo', 'categorie']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom du produit'}),
            'marque': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Marque'}),
            'prix': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'date_peremption': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'photo': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'categorie': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'nom': 'Nom',
            'marque': 'Marque',
            'prix': 'Prix (€)',
            'date_peremption': 'Date de péremption',
            'photo': 'Photo du produit',
            'categorie': 'Catégorie',
        }



class ProduitImportForm(forms.Form):
    fichier_csv = forms.FileField(
        label='Fichier CSV',
        widget=forms.FileInput(attrs={'class': 'form-control', 'accept': '.csv'}),
        help_text='Colonnes : nom, marque, prix, date_peremption (AAAA-MM-JJ), categorie_nom'
    )



class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['nom', 'prenom', 'email', 'telephone', 'adresse']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@exemple.fr'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '06 00 00 00 00'}),
            'adresse': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Adresse complète'}),
        }
        labels = {
            'nom': 'Nom',
            'prenom': 'Prénom',
            'email': 'Email',
            'telephone': 'Téléphone',
            'adresse': 'Adresse',
        }



class CommandeForm(forms.ModelForm):
    class Meta:
        model = Commande
        fields = ['client', 'statut']
        widgets = {
            'client': forms.Select(attrs={'class': 'form-select'}),
            'statut': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'client': 'Client',
            'statut': 'Statut',
        }



class LigneCommandeForm(forms.ModelForm):
    class Meta:
        model = LigneCommande
        fields = ['produit', 'quantite']
        widgets = {
            'produit': forms.Select(attrs={'class': 'form-select'}),
            'quantite': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }
        labels = {
            'produit': 'Produit',
            'quantite': 'Quantité',
        }


LigneCommandeFormSet = inlineformset_factory(
    parent_model=Commande,
    model=LigneCommande,
    form=LigneCommandeForm,
    extra=1,
    can_delete=True,
    min_num=1,
    validate_min=True,
)

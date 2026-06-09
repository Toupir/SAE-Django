from django.db import models

from django.db import models


class Categorie(models.Model):
    id_categorie = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=100)
    descriptif = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'categorie'
        verbose_name = 'Catégorie'
        verbose_name_plural = 'Catégories'

    def __str__(self):
        return self.nom


class Produit(models.Model):
    id_produit = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=150)
    date_peremption = models.DateField()
    photo = models.ImageField(upload_to='produits/', blank=True, null=True)
    marque = models.CharField(max_length=100)
    prix = models.DecimalField(max_digits=8, decimal_places=2)
    id_categorie = models.ForeignKey(
        Categorie,
        on_delete=models.SET_NULL,
        null=True,
        db_column='id_categorie'
    )

    class Meta:
        db_table = 'produit'
        verbose_name = 'Produit'
        verbose_name_plural = 'Produits'

    def __str__(self):
        return self.nom


#PAS FAIT LE MAKEMIGRATION ET TT

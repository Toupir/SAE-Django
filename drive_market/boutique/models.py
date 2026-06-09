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
    date_peremption = models.DateField(blank=True, null=True)
    photo = models.ImageField(upload_to='produits/', blank=True, null=True)
    marque = models.CharField(max_length=100, blank=True)
    prix = models.DecimalField(max_digits=8, decimal_places=2)
    id_categorie = models.ForeignKey(
        Categorie,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='produits',
        db_column='id_categorie'
    )

    class Meta:
        db_table = 'produit'
        verbose_name = 'Produit'
        verbose_name_plural = 'Produits'

    def __str__(self):
        return self.nom


class Client(models.Model):
    # numero_client = pk auto (id)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_inscription = models.DateField(auto_now_add=True)
    adresse = models.TextField()

    class Meta:
        db_table = 'client'
        ordering = ['nom', 'prenom']

    def __str__(self):
        return f"{self.prenom} {self.nom}"


class Commande(models.Model):
    # numero_commande = pk auto (id)
    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE,
        related_name='commandes'
    )
    date = models.DateField(auto_now_add=True)

    # Relation M2M vers Produit via LigneCommande
    produits = models.ManyToManyField(
        Produit,
        through='LigneCommande',
        related_name='commandes'
    )

    class Meta:
        db_table = 'commande'
        ordering = ['-date']

    def total(self):
        return sum(ligne.sous_total() for ligne in self.lignes.all())

    def __str__(self):
        return f"Commande #{self.pk} — {self.client} — {self.date}"


class LigneCommande(models.Model):
    # Table intermédiaire M2M avec quantité
    commande = models.ForeignKey(
        Commande,
        on_delete=models.CASCADE,
        related_name='lignes'
    )
    produit = models.ForeignKey(
        Produit,
        on_delete=models.CASCADE,
        related_name='lignes'
    )
    quantite = models.PositiveIntegerField(default=1)

    class Meta:
        db_table = 'ligne_commande'
        unique_together = ('commande', 'produit')

    def sous_total(self):
        return self.produit.prix * self.quantite

    def __str__(self):
        return f"{self.quantite} x {self.produit} → {self.commande}"

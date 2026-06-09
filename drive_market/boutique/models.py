from django.db import models



class Categorie(models.Model):
    nom = models.CharField(max_length=100)
    descriptif = models.TextField(blank=True)

    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ['nom']

    def __str__(self):
        return self.nom



class Produit(models.Model):
    nom = models.CharField(max_length=200)
    marque = models.CharField(max_length=100, blank=True)
    prix = models.DecimalField(max_digits=8, decimal_places=2)
    date_peremption = models.DateField(null=True, blank=True)
    photo = models.ImageField(upload_to='produits/', null=True, blank=True)
    categorie = models.ForeignKey(
        Categorie,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='produits'
    )

    class Meta:
        verbose_name = "Produit"
        verbose_name_plural = "Produits"
        ordering = ['nom']

    def __str__(self):
        return f"{self.nom} ({self.marque})" if self.marque else self.nom



class Client(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    telephone = models.CharField(max_length=20, blank=True)
    date_inscription = models.DateField(auto_now_add=True)
    adresse = models.TextField()

    class Meta:
        verbose_name = "Client"
        verbose_name_plural = "Clients"
        ordering = ['nom', 'prenom']

    def __str__(self):
        return f"{self.prenom} {self.nom}"



class Commande(models.Model):
    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE,
        related_name='commandes'
    )
    date = models.DateField(auto_now_add=True)
    statut = models.CharField(max_length=20, choices=[
        ('en_attente', 'En attente'),
        ('confirmee', 'Confirmée'),
        ('livree', 'Livrée'),
        ('annulee', 'Annulée'),
    ], default='en_attente')
    produits = models.ManyToManyField(
        Produit,
        through='LigneCommande',
        related_name='commandes'
    )

    class Meta:
        verbose_name = "Commande"
        verbose_name_plural = "Commandes"
        ordering = ['-date']

    def total(self):
        return sum(
            ligne.produit.prix * ligne.quantite
            for ligne in self.lignes.all()
        )

    def __str__(self):
        return f"Commande #{self.pk} – {self.client} – {self.date}"



class LigneCommande(models.Model):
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
        verbose_name = "Ligne de commande"
        unique_together = ('commande', 'produit')

    def sous_total(self):
        return self.produit.prix * self.quantite

    def __str__(self):
        return f"{self.quantite}x {self.produit} → {self.commande}"

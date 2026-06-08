from django.db import models


class Categorie(models.Model):
    nom = models.CharField(max_length=100)
    descriptif = models.TextField(blank=True)

    def __str__(self):
        return self.nom


class Produit(models.Model):
    nom = models.CharField(max_length=100)
    date_peremption = models.DateField()
    photo = models.ImageField(upload_to="produits/", blank=True, null=True)
    marque = models.CharField(max_length=100)
    prix = models.DecimalField(max_digits=8, decimal_places=2)
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nom} - {self.marque}"


class Client(models.Model):
    numero_client = models.CharField(max_length=20, unique=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_inscription = models.DateField()
    adresse = models.TextField()

    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.numero_client})"


class Commande(models.Model):
    numero_commande = models.CharField(max_length=20, unique=True)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Commande {self.numero_commande}"


class LigneCommande(models.Model):
    commande = models.ForeignKey(Commande, on_delete=models.CASCADE)
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField()

    def sous_total(self):
        return self.produit.prix * self.quantite

    def __str__(self):
        return f"{self.produit.nom} x {self.quantite}"

# 🛒 Drive Market — Projet Django Fusionné

## 5 CRUD opérationnels

| N° | Modèle        | Description                                   |
|----|---------------|-----------------------------------------------|
| 1  | Catégorie     | Gestion des familles de produits              |
| 2  | Produit       | Catalogue avec **photo uploadable**           |
| 3  | Client        | Carnet clients (nom, email, adresse...)       |
| 4  | Commande      | Commandes liées aux clients + statut          |
| 5  | LigneCommande | Détail produit/quantité par commande          |

## Installation & lancement

```bash
pip install django pillow
python manage.py migrate
python manage.py runserver
```

Puis ouvrir : http://127.0.0.1:8000

## Accès admin

http://127.0.0.1:8000/admin  
Login : **admin** / Mot de passe : **admin123**

## Fonctionnalités

- ✅ 5 CRUD complets (Create, Read, Update, Delete)
- 📸 Upload de photos pour les produits
- 📥 Import CSV de produits en masse
- 🎨 Interface CSS moderne et responsive
- 📊 Page d'accueil avec statistiques
- 🔍 Filtrage des produits par catégorie
- 🧾 Commandes avec formset multi-lignes
- ⚙️ Interface admin Django complète

## Structure

```
drive_market/
├── boutique/
│   ├── models.py          ← 5 modèles
│   ├── views.py           ← toutes les vues CRUD
│   ├── forms.py           ← formulaires + formset
│   ├── urls.py            ← routes
│   ├── admin.py           ← back-office
│   ├── static/boutique/style.css
│   └── templates/boutique/
│       ├── base.html      ← template de base avec navbar CSS
│       ├── accueil.html   ← page d'accueil
│       ├── categorie_*.html
│       ├── produit_*.html
│       ├── client_*.html
│       └── commande_*.html
└── drive_market/
    ├── settings.py
    └── urls.py
```

# Django + Inertia.js + React + Tailwind CSS

Application Django moderne avec **architecture frontend/backend séparée**, utilisant Inertia.js pour une navigation fluide (SPA-like), React avec organisation modulaire, et Tailwind CSS pour le design.

## ✨ Caractéristiques

- ✅ **Architecture modulaire** : Frontend et Backend séparés
- ✅ **Backend Django** avec routing classique
- ✅ **Inertia.js** pour navigation fluide (pas de rechargement complet)
- ✅ **React 18** avec organisation par modules fonctionnels
- ✅ **Vite 5** pour build ultra-rapide avec HMR
- ✅ **Tailwind CSS 4** pour design moderne et responsive
- ✅ **Dashboard** avec statistiques en temps réel
- ✅ **CRUD complet** pour les produits
- ✅ **Pas de REST API** - Django utilise `inertia_render()` directement
- ✅ **SQLite** pour le développement

## 📁 Structure du Projet

```
django-inertia/
│
├── 📂 backend/                    # 🐍 DJANGO (Python)
│   ├── config/                    # Configuration Django
│   ├── products/                  # App produits
│   │   ├── models.py             # Modèle Product
│   │   ├── views.py              # Vues avec inertia_render()
│   │   └── urls.py               # Routes
│   ├── templates/base.html        # Template principal
│   ├── manage.py
│   └── requirements.txt
│
├── 📂 frontend/                   # ⚛️ REACT (JavaScript)
│   └── src/
│       ├── main.jsx              # Point d'entrée
│       ├── modules/              # 📦 Modules par fonctionnalité
│       │   ├── product/
│       │   │   └── pages/
│       │   │       ├── ProductList.jsx
│       │   │       ├── ProductAdd.jsx
│       │   │       └── ProductEdit.jsx
│       │   └── auth/
│       │       └── pages/
│       │           └── Login.jsx
│       └── shared/               # 🔧 Code partagé
│           ├── layouts/Layout.jsx
│           ├── pages/Dashboard.jsx
│           └── styles/index.css
│
├── vite.config.js                # Configuration Vite
├── package.json                  # Dépendances NPM
└── 📚 Documentation/
    ├── START.md                  # 🚀 Démarrage rapide
    ├── INDEX.md                  # 📚 Index de la doc
    └── README_NEW_STRUCTURE.md   # 📖 Architecture détaillée
```

## 🚀 Démarrage Rapide

### Prérequis
- Python 3.8+
- Node.js 18+
- npm ou yarn

### Installation

**1. Cloner le projet**
```bash
git clone <votre-repo>
cd django-inertia
```

**2. Installer les dépendances**

Backend (Python):
```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux/Mac
pip install -r requirements.txt
```

Frontend (Node.js):
```bash
npm install
```

**3. Lancer les serveurs**

Terminal 1 - Django (port 8000):
```bash
cd backend
venv\Scripts\activate
python manage.py migrate
python manage.py runserver
```

Terminal 2 - Vite (port 5173):
```bash
npm run dev
```

**4. Accéder à l'application**
- 🏠 Dashboard: http://localhost:8000/
- 📦 Produits: http://localhost:8000/products/

### Données de Test

```bash
cd backend
python create_test_data.py
```

## 📖 Documentation Complète

- 🚀 **[START.md](START.md)** - Guide de démarrage en 3 étapes
- 📚 **[INDEX.md](INDEX.md)** - Index de toute la documentation
- 📖 **[README_NEW_STRUCTURE.md](README_NEW_STRUCTURE.md)** - Architecture détaillée
- 🔄 **[MIGRATION_GUIDE.md](MIGRATION_GUIDE.md)** - Guide de migration
- ✅ **[VERIFICATION.md](VERIFICATION.md)** - Tests et validation
- 📦 **[frontend/src/modules/README.md](frontend/src/modules/README.md)** - Guide des modules

## 🎯 Architecture Modulaire

### Pourquoi cette organisation ?

#### ✅ Avantages
- **Séparation claire** backend/frontend
- **Code organisé par fonctionnalité** (produits, auth, etc.)
- **Scalabilité** : facile d'ajouter de nouveaux modules
- **Collaboration** : backend et frontend indépendants
- **Maintenance** : structure claire et prévisible

#### 📦 Concept de Modules

Chaque module représente une fonctionnalité métier :

```
modules/
├── product/          # Tout sur les produits
│   └── pages/
│       ├── ProductList.jsx
│       ├── ProductAdd.jsx
│       └── ProductEdit.jsx
└── auth/            # Tout sur l'authentification
    └── pages/
        └── Login.jsx
```

### Ajouter un Nouveau Module

**Exemple : Module "Category"**

1. Créer la structure :
```bash
mkdir -p frontend/src/modules/category/pages
```

2. Créer une page React :
```javascript
// frontend/src/modules/category/pages/CategoryList.jsx
import { Link } from '@inertiajs/react'
import Layout from '../../../shared/layouts/Layout'

export default function CategoryList({ categories }) {
  return (
    <Layout>
      <h1>Catégories</h1>
      {/* Votre code */}
    </Layout>
  )
}
```

3. Créer la vue Django :
```python
# backend/categories/views.py
from inertia import inertia_render

def category_list(request):
    categories = Category.objects.all()
    return inertia_render(request, 'modules/category/pages/CategoryList', {
        'categories': list(categories.values())
    })
```

✅ **C'est tout !** Inertia trouve automatiquement la page.

Plus de détails dans [START.md](START.md#-ajouter-un-nouveau-module)

## 🛠️ Technologies

### Backend
- Django 4.2
- inertia-django 0.6+
- SQLite

### Frontend
- React 18
- @inertiajs/react
- Vite 5 avec @vitejs/plugin-react-swc
- Tailwind CSS 4
- @tailwindcss/postcss

## 📊 Fonctionnalités

### Dashboard
- Total des produits
- Stock total
- Alertes stock bas (≤10 unités)
- Alertes rupture de stock
- Actions rapides

### Gestion Produits
- Liste avec badges de stock colorés
- Formulaire d'ajout avec validation
- Formulaire de modification
- Suppression avec confirmation
- Navigation fluide sans rechargement

### Design
- Interface moderne avec Tailwind CSS
- Navigation avec état actif
- Formulaires stylisés
- Composants responsive
- Badges de statut colorés

## 🔧 Commandes Utiles

### Développement
```bash
# Démarrer Django
cd backend && python manage.py runserver

# Démarrer Vite
npm run dev

# Créer des migrations
cd backend && python manage.py makemigrations

# Appliquer les migrations
cd backend && python manage.py migrate
```

### Production
```bash
# Build du frontend
npm run build

# Collecter les fichiers statiques
cd backend && python manage.py collectstatic
```

## 🐛 Dépannage

### Pages ne s'affichent pas
- ✅ Les 2 serveurs tournent ? (Django + Vite)
- ✅ URL correcte ? http://localhost:8000 (pas 5173)

### Styles ne chargent pas
- ✅ Vite tourne sur le port 5173 ?
- ✅ Vérifier http://localhost:5173

### Erreurs d'import
- ✅ Vérifier les chemins relatifs (`../../../shared/`)
- ✅ Vérifier que les fichiers existent

Plus de détails dans [VERIFICATION.md](VERIFICATION.md#-dépannage-rapide)

## 📚 Ressources

- [Documentation Inertia.js](https://inertiajs.com/)
- [Documentation Django](https://docs.djangoproject.com/)
- [Documentation React](https://react.dev/)
- [Documentation Tailwind CSS](https://tailwindcss.com/)
- [Documentation Vite](https://vitejs.dev/)

## 🤝 Contribution

1. Fork le projet
2. Créer une branche (`git checkout -b feature/AmazingFeature`)
3. Commit les changements (`git commit -m 'Add AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📝 Licence

Ce projet est sous licence MIT.

## 🙏 Remerciements

- Django Team
- Inertia.js Team
- React Team
- Tailwind CSS Team
- Vite Team

---

**Besoin d'aide ?** Consultez la [documentation complète](INDEX.md) ou ouvrez une issue !

**Prêt à coder ?**
```bash
cd backend && python manage.py runserver
npm run dev
```

Bon développement ! 🚀

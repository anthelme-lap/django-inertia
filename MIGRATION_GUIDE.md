# Guide de Migration vers la Nouvelle Architecture

## 🔄 Changements Principaux

### Ancienne Structure
```
django-inertia/
├── config/
├── products/
├── templates/
├── src/
│   ├── main.jsx
│   ├── Pages/
│   └── Components/
├── manage.py
└── vite.config.js
```

### Nouvelle Structure
```
django-inertia/
├── backend/              # ← Tout Django ici
│   ├── config/
│   ├── products/
│   ├── templates/
│   └── manage.py
├── frontend/             # ← Tout React ici
│   └── src/
│       ├── modules/      # ← Par fonctionnalité
│       └── shared/       # ← Code partagé
└── vite.config.js
```

## 📝 Modifications Nécessaires

### 1. Mise à jour de `vite.config.js`


**Après:**
```javascript
export default defineConfig({
  plugins: [react()],
  root: './frontend',                    // ← Changé
  build: {
    outDir: '../backend/static/dist',    // ← Changé
    rollupOptions: {
      input: {
        main: resolve('./frontend/src/main.jsx'),  // ← Changé
      },
    },
  },
})
```

### 2. Mise à jour de `frontend/src/main.jsx`

**Avant:**
```javascript
createInertiaApp({
  resolve: name => {
    const pages = import.meta.glob('./Pages/**/*.jsx', { eager: true })
    return pages[`./Pages/${name}.jsx`]
  },
  setup({ el, App, props }) {
    createRoot(el).render(<App {...props} />)
  },
})
```

**Après:**
```javascript
createInertiaApp({
  resolve: name => {
    // Charger depuis modules et shared
    const pages = import.meta.glob('./modules/**/pages/*.jsx', { eager: true })
    const sharedPages = import.meta.glob('./shared/pages/*.jsx', { eager: true })

    // Chercher dans modules
    for (const path in pages) {
      if (path.includes(`/${name}.jsx`)) {
        return pages[path]
      }
    }

    // Chercher dans shared
    for (const path in sharedPages) {
      if (path.includes(`/${name}.jsx`)) {
        return sharedPages[path]
      }
    }

    throw new Error(`Page not found: ${name}`)
  },
  setup({ el, App, props }) {
    createRoot(el).render(<App {...props} />)
  },
})
```

### 3. Mise à jour des imports dans les composants React

**Avant:**
```javascript
import Layout from '../Components/Layout'
import './index.css'
```

**Après:**
```javascript
import Layout from '../../../shared/layouts/Layout'
import './shared/styles/index.css'
```

### 4. Réorganisation des fichiers

**Pages produits:**
- `src/Pages/ProductList.jsx` → `frontend/src/modules/product/pages/ProductList.jsx`
- `src/Pages/ProductAdd.jsx` → `frontend/src/modules/product/pages/ProductAdd.jsx`
- `src/Pages/ProductEdit.jsx` → `frontend/src/modules/product/pages/ProductEdit.jsx`

**Pages partagées:**
- `src/Pages/Dashboard.jsx` → `frontend/src/shared/pages/Dashboard.jsx`

**Layouts:**
- `src/Components/Layout.jsx` → `frontend/src/shared/layouts/Layout.jsx`

**Styles:**
- `src/index.css` → `frontend/src/shared/styles/index.css`

### 5. Commandes mises à jour

**Démarrer Django:**
```bash
# Avant
python manage.py runserver

# Après
cd backend
python manage.py runserver
```

**Créer des données de test:**
```bash
# Avant
python create_test_data.py

# Après
cd backend
python create_test_data.py
```

## ✅ Checklist de Migration

- [ ] Déplacer les fichiers Django vers `backend/`
- [ ] Déplacer les fichiers React vers `frontend/src/`
- [ ] Organiser React par modules (`modules/product/`, `modules/auth/`)
- [ ] Créer le dossier `shared/` pour le code partagé
- [ ] Mettre à jour `vite.config.js` avec les nouveaux chemins
- [ ] Mettre à jour `frontend/src/main.jsx` avec le nouveau resolver
- [ ] Mettre à jour tous les imports dans les composants React
- [ ] Tester que le serveur Django démarre (`cd backend && python manage.py runserver`)
- [ ] Tester que Vite démarre (`npm run dev`)
- [ ] Tester toutes les pages dans le navigateur
- [ ] Vérifier que le HMR fonctionne

## 🎯 Avantages de la Migration

### Organisation
- ✅ Séparation claire backend/frontend
- ✅ Code React organisé par fonctionnalité
- ✅ Plus facile de trouver les fichiers

### Scalabilité
- ✅ Facile d'ajouter de nouveaux modules
- ✅ Chaque module est indépendant
- ✅ Code partagé centralisé

### Collaboration
- ✅ Les développeurs backend travaillent dans `backend/`
- ✅ Les développeurs frontend travaillent dans `frontend/`
- ✅ Moins de conflits Git

### Maintenance
- ✅ Structure plus claire
- ✅ Plus facile de refactoriser
- ✅ Tests plus simples à organiser

## 🚨 Points d'Attention

### Django Settings
Le fichier `backend/config/settings.py` doit pointer vers le bon dossier templates :
```python
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # ← Doit pointer vers backend/templates
        'APP_DIRS': True,
        # ...
    },
]
```

### Vite Root
La configuration `root: './frontend'` dans `vite.config.js` fait que tous les chemins Vite sont relatifs à `frontend/`. Les imports dans les composants React restent simples :
```javascript
// ✅ Correct
import Layout from '../../../shared/layouts/Layout'

// ❌ Incorrect (pas besoin de ../frontend/)
import Layout from '../../../frontend/shared/layouts/Layout'
```

### Git Ignore
Assurez-vous que votre `.gitignore` inclut :
```
backend/db.sqlite3
backend/static/dist/
node_modules/
venv/
__pycache__/
*.pyc
```

## 📚 Prochaines Étapes

Après la migration, vous pouvez :

1. **Ajouter de nouveaux modules** :
   - `frontend/src/modules/category/`
   - `frontend/src/modules/orders/`
   - `frontend/src/modules/users/`

2. **Enrichir le module auth** :
   - Pages de login/logout
   - Registration
   - Reset password

3. **Créer des composants partagés** :
   - `frontend/src/shared/components/Button.jsx`
   - `frontend/src/shared/components/Card.jsx`
   - `frontend/src/shared/components/Modal.jsx`

4. **Organiser les styles** :
   - `frontend/src/shared/styles/variables.css`
   - `frontend/src/shared/styles/components.css`
   - Styles spécifiques par module

## 🆘 En cas de Problème

### Les pages ne s'affichent pas
1. Vérifiez que Vite tourne sur le port 5173
2. Vérifiez les chemins dans `vite.config.js`
3. Vérifiez le resolver dans `main.jsx`

### Import errors
1. Vérifiez les chemins relatifs (`../../../shared/`)
2. Vérifiez que les fichiers existent dans `frontend/src/`

### Django ne trouve pas les templates
1. Vérifiez `TEMPLATES.DIRS` dans `settings.py`
2. Vérifiez que `base.html` est dans `backend/templates/`

### Build ne fonctionne pas
1. Vérifiez `outDir: '../backend/static/dist'` dans `vite.config.js`
2. Vérifiez que le dossier `backend/static/` existe

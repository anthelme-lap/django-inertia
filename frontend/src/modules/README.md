# 📦 Modules Frontend

## 🎯 Concept

Chaque **module** représente une **fonctionnalité métier** de l'application.
Un module contient toutes les pages, composants et logique liés à cette fonctionnalité.

## 📁 Structure d'un Module

```
modules/
└── nom-du-module/
    ├── pages/            # Pages Inertia (appelées depuis Django)
    │   ├── List.jsx
    │   ├── Add.jsx
    │   └── Edit.jsx
    ├── components/       # Composants spécifiques au module
    │   ├── Card.jsx
    │   └── Form.jsx
    ├── hooks/           # Hooks React custom (optionnel)
    │   └── useModuleData.js
    └── utils/           # Fonctions utilitaires (optionnel)
        └── helpers.js
```

## 📦 Modules Actuels

### `product/` - Gestion des Produits
- **Pages**:
  - `ProductList.jsx` - Liste tous les produits
  - `ProductAdd.jsx` - Formulaire d'ajout
  - `ProductEdit.jsx` - Formulaire de modification

- **Fonctionnalités**:
  - Affichage en tableau
  - Badges de stock (vert/jaune/rouge)
  - CRUD complet
  - Validation des formulaires

### `auth/` - Authentification
- **Pages**:
  - `Login.jsx` - Page de connexion

- **Fonctionnalités** (à compléter):
  - Login
  - Logout
  - Register
  - Password reset

## ➕ Ajouter un Nouveau Module

### Exemple: Module "orders" (Commandes)

**1. Créer la structure:**
```bash
mkdir -p frontend/src/modules/orders/pages
mkdir -p frontend/src/modules/orders/components
```

**2. Créer les pages:**

```javascript
// modules/orders/pages/OrderList.jsx
import { Link } from '@inertiajs/react'
import Layout from '../../../shared/layouts/Layout'

export default function OrderList({ orders }) {
  return (
    <Layout>
      <h1>Mes Commandes</h1>
      <div>
        {orders.map(order => (
          <div key={order.id}>
            <h3>Commande #{order.id}</h3>
            <p>Total: {order.total} €</p>
          </div>
        ))}
      </div>
    </Layout>
  )
}
```

**3. Créer un composant spécifique:**

```javascript
// modules/orders/components/OrderCard.jsx
export default function OrderCard({ order }) {
  return (
    <div className="bg-white p-4 rounded-lg shadow">
      <h3 className="font-bold">Commande #{order.id}</h3>
      <p>Total: {order.total} €</p>
      <span className={`badge ${order.status === 'pending' ? 'bg-yellow-500' : 'bg-green-500'}`}>
        {order.status}
      </span>
    </div>
  )
}
```

**4. Utiliser le composant dans la page:**

```javascript
// modules/orders/pages/OrderList.jsx
import Layout from '../../../shared/layouts/Layout'
import OrderCard from '../components/OrderCard'

export default function OrderList({ orders }) {
  return (
    <Layout>
      <h1>Mes Commandes</h1>
      <div className="grid grid-cols-1 gap-4">
        {orders.map(order => (
          <OrderCard key={order.id} order={order} />
        ))}
      </div>
    </Layout>
  )
}
```

**5. Créer la vue Django:**

```python
# backend/orders/views.py
from inertia import inertia_render
from .models import Order

def order_list(request):
    orders = Order.objects.filter(user=request.user)
    return inertia_render(request, 'modules/orders/pages/OrderList', {
        'orders': list(orders.values())
    })
```

## 🔗 Lier un Module au Routing Django

### Dans Django (`backend/config/urls.py`):
```python
from orders.views import order_list, order_detail

urlpatterns = [
    path('orders/', order_list, name='orders'),
    path('orders/<int:id>/', order_detail, name='order-detail'),
]
```

### La vue Django fait le pont:
```python
# backend/orders/views.py
def order_list(request):
    # 1. Récupérer les données
    orders = Order.objects.all()

    # 2. Inertia résout automatiquement le chemin vers le composant React
    return inertia_render(
        request,
        'modules/orders/pages/OrderList',  # ← Chemin vers le composant
        {'orders': list(orders.values())}
    )
```

### Résolution automatique:
```
'modules/orders/pages/OrderList'
         ↓
frontend/src/modules/orders/pages/OrderList.jsx
```

## 🎨 Bonnes Pratiques

### 1. **Un module = une fonctionnalité**
- ✅ `product/` pour tout ce qui concerne les produits
- ✅ `auth/` pour l'authentification
- ✅ `orders/` pour les commandes
- ❌ Ne pas mettre tous les composants dans un seul module

### 2. **Pages vs Composants**
- **Pages** (`pages/`): Composants appelés directement par Django via Inertia
- **Composants** (`components/`): Composants réutilisables dans les pages du module

### 3. **Imports relatifs**
```javascript
// ✅ Bon - Import depuis shared
import Layout from '../../../shared/layouts/Layout'

// ✅ Bon - Import depuis le même module
import OrderCard from '../components/OrderCard'

// ❌ Mauvais - Chemins absolus
import Layout from '/frontend/src/shared/layouts/Layout'
```

### 4. **Nommage cohérent**
- Composants: `PascalCase` (ex: `OrderList.jsx`, `OrderCard.jsx`)
- Fichiers utilitaires: `camelCase` (ex: `formatDate.js`)
- Modules: `kebab-case` (ex: `order-items/`, `user-profile/`)

### 5. **Code partagé dans `shared/`**
- Si un composant est utilisé par **plusieurs modules** → `shared/components/`
- Si une page n'appartient à aucun module spécifique → `shared/pages/`

## 📊 Quand créer un nouveau module ?

### ✅ Créer un module si:
- La fonctionnalité a plusieurs pages liées
- Il y a des composants spécifiques à cette fonctionnalité
- La fonctionnalité a sa propre logique métier

### ❌ Ne pas créer de module si:
- C'est juste un composant réutilisable → `shared/components/`
- C'est une page unique sans logique spécifique → `shared/pages/`

## 🗂️ Exemples de Modules Possibles

- `product/` - Gestion des produits ✅ (créé)
- `category/` - Gestion des catégories
- `auth/` - Authentification ✅ (créé)
- `user-profile/` - Profil utilisateur
- `orders/` - Gestion des commandes
- `cart/` - Panier d'achat
- `dashboard/` - Statistiques et analytics
- `settings/` - Paramètres de l'application
- `reports/` - Génération de rapports
- `inventory/` - Gestion du stock
- `customers/` - Gestion des clients

## 🔍 Structure Recommandée Complète

```
modules/
├── product/
│   ├── pages/
│   │   ├── ProductList.jsx
│   │   ├── ProductAdd.jsx
│   │   └── ProductEdit.jsx
│   ├── components/
│   │   ├── ProductCard.jsx
│   │   └── ProductForm.jsx
│   └── utils/
│       └── productHelpers.js
│
├── orders/
│   ├── pages/
│   │   ├── OrderList.jsx
│   │   └── OrderDetail.jsx
│   ├── components/
│   │   ├── OrderCard.jsx
│   │   ├── OrderStatus.jsx
│   │   └── OrderItems.jsx
│   └── hooks/
│       └── useOrderStatus.js
│
└── auth/
    ├── pages/
    │   ├── Login.jsx
    │   ├── Register.jsx
    │   └── ResetPassword.jsx
    └── components/
        └── AuthForm.jsx
```

## 💡 Conseils

1. **Gardez les modules petits et focalisés**
2. **Évitez les dépendances entre modules**
3. **Mettez le code partagé dans `shared/`**
4. **Documentez les composants complexes**
5. **Testez chaque module indépendamment**

---

**Question ?** Consultez [README_NEW_STRUCTURE.md](../../../README_NEW_STRUCTURE.md) pour plus de détails.

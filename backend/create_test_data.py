import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Product

# Supprime les données existantes
Product.objects.all().delete()

# Crée des produits de test
products = [
    {
        'name': 'Laptop Dell XPS 15',
        'description': 'Ordinateur portable haute performance avec écran 4K',
        'price': 1499.99,
        'stock': 15
    },
    {
        'name': 'iPhone 14 Pro',
        'description': 'Smartphone Apple dernière génération',
        'price': 1099.00,
        'stock': 8
    },
    {
        'name': 'Casque Sony WH-1000XM5',
        'description': 'Casque sans fil à réduction de bruit active',
        'price': 349.99,
        'stock': 0
    },
    {
        'name': 'Clavier mécanique Keychron K2',
        'description': 'Clavier mécanique sans fil 75%',
        'price': 89.99,
        'stock': 25
    },
    {
        'name': 'Souris Logitech MX Master 3S',
        'description': 'Souris ergonomique sans fil',
        'price': 99.99,
        'stock': 5
    },
    {
        'name': 'Webcam Logitech C920',
        'description': 'Webcam Full HD 1080p',
        'price': 69.99,
        'stock': 0
    },
    {
        'name': 'Écran LG UltraWide 34"',
        'description': 'Moniteur ultra-large 3440x1440',
        'price': 599.99,
        'stock': 12
    },
]

for product_data in products:
    Product.objects.create(**product_data)

print(f"OK - {len(products)} produits de test crees avec succes!")
print("\nStatistiques:")
print(f"- Total produits: {Product.objects.count()}")
print(f"- Stock total: {sum(p.stock for p in Product.objects.all())} unites")
print(f"- Stock bas (<=10): {Product.objects.filter(stock__lte=10, stock__gt=0).count()}")
print(f"- Rupture de stock: {Product.objects.filter(stock=0).count()}")

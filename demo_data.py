import os
import django

# 🔴 VERY IMPORTANT
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'product_management.settings')
django.setup()

from management.models import registermodel, Category, Product, productimage
from django.core.files.uploadedfile import SimpleUploadedFile
import random

# ------------------------
# USERS
# ------------------------
users = []
admin = []
for i in range(1, 11):
    user = registermodel.objects.create(
        name=f"User{i}",
        email=f"user{i}@example.com",
        phone=f"900000000{i}",
        password="password123",
        address=f"Address {i}",
        gender=random.choice(["Male", "Female"]),
        role="User",
        profilepicture=SimpleUploadedFile(
            name=f"profile{i}.jpg",
            content=b'',
            content_type='image/jpeg'
        )
    )
    admin = registermodel.objects.create(
        name=f"Admin{i}",
        email=f"admin{i}@example.com",
        phone=f"900000000{i+10}",
        password="password123",
        address=f"Address {i+10}",
        gender=random.choice(["Male", "Female"]),
        role="admin",
        profilepicture=SimpleUploadedFile(
            name=f"profile{i+10}.jpg",
            content=b'',
            content_type='image/jpeg'
        )
    )
    users.append(user)
    admin.append(admin)

print("✅ Users created")

# ------------------------
# CATEGORIES
# ------------------------
category_names = [
    "Electronics", "Clothing", "Books", "Home",
    "Sports", "Beauty", "Toys", "Furniture",
    "Groceries", "Automobile"
]

categories = [Category.objects.create(name=n) for n in category_names]
print("✅ Categories created")

# ------------------------
# PRODUCTS
# ------------------------
products = []
for i in range(1, 51):
    product = Product.objects.create(
        name=f"Product {i}",
        category=random.choice(categories),
        price=random.randint(100, 50000),
        description=f"Description {i}",
        status=random.choice(["Available", "Unavailable"]),
        admin=random.choice(admin),
        image=SimpleUploadedFile(
            name=f"product{i}.jpg",
            content=b'',
            content_type='image/jpeg'
        )
    )
    products.append(product)

print("✅ Products created")

# ------------------------
# PRODUCT IMAGES
# ------------------------
for product in products:
    for j in range(random.randint(1, 3)):
        productimage.objects.create(
            productid=product,
            pimage=SimpleUploadedFile(
                name=f"{product.name}_{j}.jpg",
                content=b'',
                content_type='image/jpeg'
            )
        )

print("🎉 DEMO DATA INSERTED SUCCESSFULLY")

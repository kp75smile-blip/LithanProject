import random, json
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.db import transaction

from smartshop.models import (
    Category,
    Product,
    UserProductInteraction,
    UserPreference,
)

class Command(BaseCommand):
    help = "Seed SmartShop database"

    def handle(self, *args, **kwargs):
        self.stdout.write("🌱 Seeding SmartShop data...")

        try:
            with transaction.atomic():
                self.create_users()
                self.create_categories_products()
                self.create_interactions()
                self.create_preferences()

        except Exception as e:
            self.stdout.write(self.style.ERROR("❌ Seed failed"))
            self.stdout.write(self.style.ERROR(str(e)))
            raise

        self.stdout.write(self.style.SUCCESS("✅ Seeding completed successfully"))

    # -------------------------
    def create_users(self):
        self.stdout.write("👤 Creating users...")
        for i in range(1, 21):
            user, created = User.objects.get_or_create(
                username=f"user{i}",
                defaults={"email": f"user{i}@example.com"},
            )
            if created:
                user.set_password("password123")
                user.save()

    # -------------------------
    def create_categories_products(self):
        self.stdout.write("📦 Creating categories & products...")
        self.categories = []
        self.products = []

        category_names = ["Electronics", "Fashion", "Books", "Home", "Sports"]

        for name in category_names:
            cat, _ = Category.objects.get_or_create(
                name=name,
                defaults={"description": f"{name} products"},
            )
            self.categories.append(cat)

        for cat in self.categories:
            for i in range(1, 11):
                product, _ = Product.objects.get_or_create(
                    name=f"{cat.name} Product {i}",
                    category=cat,
                    defaults={
                        "price": random.randint(20, 500),
                        "description": f"{cat.name} item",
                    },
                )
                self.products.append(product)

    # -------------------------
    def create_interactions(self):
        self.stdout.write("📊 Creating interactions...")
        users = User.objects.all()
        weights = {
            "view": 1.0,
            "click": 2.0,
            "add_to_cart": 3.0,
            "purchase": 5.0,
        }

        for user in users:
            for product in random.sample(self.products, 10):
                action = random.choice(list(weights.keys()))
                UserProductInteraction.objects.create(
                    user=user,
                    product=product,
                    interaction_type=action,
                    interaction_value=weights[action],
                )

    # -------------------------
    def create_preferences(self):
        self.stdout.write("🎯 Creating preferences...")
        cat_names = [c.name for c in self.categories]

        for user in User.objects.all():
            UserPreference.objects.update_or_create(
                user=user,
                defaults={
                    "favorite_categories": json.dumps(random.sample(cat_names, 2)),
                    "preferred_price_range": json.dumps({
                        "min": random.randint(20, 100),
                        "max": random.randint(200, 600),
                    }),
                },
            )
def create_user_interactions(self):
    from django.contrib.auth.models import User
    from smartshop.models import Product, UserProductInteraction

    user = User.objects.first()
    products = Product.objects.all()[:5]

    for product in products:
        UserProductInteraction.objects.get_or_create(
            user=user,
            product=product,
            interaction_type="view",
            defaults={"interaction_value": 3},
        )
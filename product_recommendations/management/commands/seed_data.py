from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from product_recommendations.models import (
    Category,
    Product,
    UserProfile,
    UserInteraction,
    Order,
    OrderItem,
    SearchQuery,
    ProductReview,
)
import random


class Command(BaseCommand):
    help = "Seed realistic data for smart search, recommendations, chatbot, and review summarization"

    def handle(self, *args, **kwargs):
        self.stdout.write("🌱 Seeding realistic e-commerce data...")

        # =====================================================
        # 1. Categories
        # =====================================================
        categories_data = {
            "Electronics": "Devices, gadgets, and accessories",
            "Fashion": "Clothing, footwear, and lifestyle products",
            "Books": "Educational and self-improvement books",
            "Home Appliances": "Appliances for daily home use",
        }

        categories = []
        for name, desc in categories_data.items():
            category, _ = Category.objects.get_or_create(
                name=name,
                defaults={"description": desc}
            )
            categories.append(category)

        # =====================================================
        # 2. Products (Realistic & Searchable)
        # =====================================================
        product_catalog = [
            ("Budget Smartphone", "Electronics", 199, "Affordable smartphone for students"),
            ("Gaming Laptop", "Electronics", 999, "High performance laptop for gaming"),
            ("Wireless Headphones", "Electronics", 149, "Noise cancelling wireless headphones"),
            ("Office Wear Shirt", "Fashion", 49, "Formal shirt for office use"),
            ("Running Shoes", "Fashion", 89, "Comfortable running shoes for beginners"),
            ("Atomic Habits", "Books", 29, "Best-selling self improvement book"),
            ("Python Programming", "Books", 39, "Beginner to advanced Python guide"),
            ("Microwave Oven", "Home Appliances", 249, "Compact microwave for apartments"),
            ("Vacuum Cleaner", "Home Appliances", 199, "Powerful vacuum cleaner"),
        ]

        products = []
        for name, cat_name, price, desc in product_catalog:
            category = Category.objects.get(name=cat_name)
            product, _ = Product.objects.get_or_create(
                name=name,
                defaults={
                    "category": category,
                    "price": price,
                    "description": desc,
                    "stock": random.randint(10, 50),
                    "is_active": True,
                }
            )
            products.append(product)

        # =====================================================
        # 3. Users & Profiles
        # =====================================================
        users = []
        for i in range(1, 6):
            username = f"user{i}"
            user, created = User.objects.get_or_create(
                username=username,
                defaults={"email": f"{username}@demo.com"}
            )

            if created:
                user.set_password("password123")
                user.save()

                UserProfile.objects.create(
                    user=user,
                    age=random.randint(20, 45),
                    gender=random.choice(["Male", "Female"]),
                    location=random.choice(["Singapore", "India", "UK"]),
                )

            users.append(user)

        # =====================================================
        # 4. User Interactions (Powering Recommendations)
        # =====================================================
        interaction_types = ["view", "click", "add_to_cart", "purchase"]

        for user in users:
            if UserInteraction.objects.filter(user=user).exists():
                continue

            for _ in range(random.randint(8, 15)):
                UserInteraction.objects.create(
                    user=user,
                    product=random.choice(products),
                    interaction_type=random.choice(interaction_types),
                )

        # =====================================================
        # 5. Orders & Order Items (Purchase History)
        # =====================================================
        for user in users:
            if Order.objects.filter(user=user).exists():
                continue

            order = Order.objects.create(user=user, total_amount=0)
            total = 0

            for _ in range(random.randint(1, 3)):
                product = random.choice(products)
                quantity = random.randint(1, 2)
                price = product.price * quantity

                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=quantity,
                    price=price,
                )
                total += price

            order.total_amount = total
            order.save()

        # =====================================================
        # 6. Smart Search Queries (Natural Language)
        # =====================================================
        smart_queries = [
            "Affordable smartphones for students",
            "Best laptop for gaming",
            "Office wear for professionals",
            "Good books for self improvement",
            "Home appliances for small apartments",
            "Wireless headphones under budget",
        ]

        for query in smart_queries:
            SearchQuery.objects.get_or_create(
                query_text=query,
                defaults={
                    "user": random.choice(users + [None]),
                    "ai_interpretation": "Seeded smart search query",
                }
            )

        # =====================================================
        # 7. Product Reviews (CRITICAL FOR AI SUMMARY)
        # =====================================================
        review_texts = [
            "Great quality and worth the price.",
            "Very useful and easy to use.",
            "Good value for money but delivery was slow.",
            "Excellent performance and design.",
            "Satisfied with the purchase overall.",
        ]

        for product in products:
            if ProductReview.objects.filter(product=product).exists():
                continue

            for _ in range(random.randint(4, 7)):
                ProductReview.objects.create(
                    product=product,
                    user=random.choice(users),
                    rating=random.randint(3, 5),
                    comment=random.choice(review_texts),
                )

        self.stdout.write(self.style.SUCCESS("✅ Realistic seed data created successfully."))

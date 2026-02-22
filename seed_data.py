import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "cakeshop.settings")
django.setup()

from api.models import Category, Product, Customer

def seed():
    # Clear existing data
    print("Clearing existing data...")
    Product.objects.all().delete()
    Category.objects.all().delete()
    Customer.objects.all().delete()

    # Categories
    print("Creating categories...")
    cat_birthday = Category.objects.create(name="Birthday Cakes", description="Celebration cakes for birthdays", image_url="https://loremflickr.com/600/400/birthday,cake?lock=10", is_active=True)
    cat_designer = Category.objects.create(name="Designer Cakes", description="Custom designed cakes", image_url="https://loremflickr.com/600/400/fancy,cake?lock=11", is_active=True)
    cat_fusion = Category.objects.create(name="Fusion Cakes", description="East meets West flavors", image_url="https://loremflickr.com/600/400/dessert,sweet?lock=12", is_active=True)
    cat_chocolate = Category.objects.create(name="Chocolate Lovers", description="For the chocolate obsessed", image_url="https://loremflickr.com/600/400/chocolate,cake?lock=13", is_active=True)
    cat_fruit = Category.objects.create(name="Fruit Cakes", description="Fresh fruit toppings", image_url="https://loremflickr.com/600/400/fruit,cake?lock=14", is_active=True)
    cat_occasion = Category.objects.create(name="Occasion Cakes", description="New Year, Valentine's, etc.", image_url="https://loremflickr.com/600/400/party,cake?lock=15", is_active=True)

    # Products
    print("Creating products...")
    
    # Designer
    Product.objects.create(
        category=cat_designer,
        name="Magical Unicorn Cake",
        description="Designed with bright hues and a unicorn horn, this cake is sure to delight everyone.",
        price=45.00,
        weight_kg=1.5,
        is_eggless=True,
        image_url="https://loremflickr.com/600/400/unicorn,cake?lock=1",
        stock=5
    )
    Product.objects.create(
        category=cat_designer,
        name="Rainbow Layer Cake",
        description="Vibrant colors and unique flavors. A treat for the eyes and taste buds.",
        price=40.00,
        weight_kg=1.2,
        image_url="https://loremflickr.com/600/400/rainbow,cake?lock=2",
        stock=8
    )

    # Fusion
    Product.objects.create(
        category=cat_fusion,
        name="Rasmalai Fusion Cake",
        description="Layers of sponge cake topped with rasmalai. A unique and delicious Indian fusion.",
        price=35.00,
        weight_kg=1.0,
        is_eggless=True,
        image_url="https://loremflickr.com/600/400/cake,sweet?lock=3",
        stock=12
    )

    # Chocolate
    Product.objects.create(
        category=cat_chocolate,
        name="KitKat Crunch Cake",
        description="Filled with chocolate ganache and decorated with KitKat bars.",
        price=38.00,
        weight_kg=1.2,
        image_url="https://loremflickr.com/600/400/chocolate,cake?lock=4",
        stock=10
    )
    Product.objects.create(
        category=cat_chocolate,
        name="Ferrero Rocher Indulgence",
        description="Rich chocolate ganache and Ferrero Rocher chocolates. Luxury in every bite.",
        price=55.00,
        weight_kg=1.5,
        image_url="https://loremflickr.com/600/400/chocolate,truffle?lock=5",
        stock=6
    )

    # Occasion
    Product.objects.create(
        category=cat_occasion,
        name="New Year Sparkle Cake",
        description="Start the year with sweetness and warmth.",
        price=42.00,
        weight_kg=1.0,
        image_url="https://loremflickr.com/600/400/celebration,cake?lock=6",
        stock=20
    )
    Product.objects.create(
        category=cat_occasion,
        name="Valentine's Red Velvet Heart",
        description="Heart-shaped red velvet cake for your special someone.",
        price=32.00,
        weight_kg=0.8,
        image_url="https://loremflickr.com/600/400/red,velvet,cake?lock=7",
        stock=15
    )

    # Fruit
    Product.objects.create(
        category=cat_fruit,
        name="Midnight Blueberry Cheesecake",
        description="Smooth, refined, and bursting with blueberry flavor.",
        price=28.00,
        weight_kg=1.0,
        image_url="https://loremflickr.com/600/400/blueberry,cake?lock=8",
        stock=8
    )
    
    # Classic
    Product.objects.create(
        category=cat_birthday,
        name="Classic Butterscotch",
        description="Comforting and familiar butterscotch crunch.",
        price=22.00,
        weight_kg=0.5,
        image_url="https://loremflickr.com/600/400/cake?lock=9",
        stock=25
    )

    # Customers
    print("Creating customers...")
    Customer.objects.create(
        first_name="Alice", last_name="Smith", email="alice@example.com", phone="555-0101",
        address_line1="123 Maple St", city="Springfield", state="IL", postal_code="62704"
    )
    Customer.objects.create(
        first_name="Bob", last_name="Jones", email="bob@example.com", phone="555-0102",
        address_line1="456 Oak Ave", city="Shelbyville", state="IL", postal_code="62565"
    )

    print("Data seeded successfully!")

if __name__ == "__main__":
    seed()

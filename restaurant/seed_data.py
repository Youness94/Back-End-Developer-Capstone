from restaurant.models import Menu
from django.utils import timezone
def seed_menu():
    items = [
        {"title": "Grilled Chicken Sandwich", "price": 9.99, "inventory": 25},
        {"title": "Spaghetti Bolognese", "price": 12.50, "inventory": 18},
        {"title": "Caesar Salad", "price": 8.75, "inventory": 30},
        {"title": "Margherita Pizza", "price": 11.00, "inventory": 22},
        {"title": "Beef Burger Deluxe", "price": 13.25, "inventory": 15},
    ]

    for item in items:
        Menu.objects.get_or_create(**item)
    print("✅ 5 menu items added successfully!")

def seed_bookings():
    bookings = [
        {"name": "John Doe", "no_of_guests": 2, "booking_date": timezone.now()},
        {"name": "Sarah Smith", "no_of_guests": 4, "booking_date": timezone.now()},
        {"name": "Michael Brown", "no_of_guests": 3, "booking_date": timezone.now()},
        {"name": "Emma Davis", "no_of_guests": 5, "booking_date": timezone.now()},
        {"name": "William Johnson", "no_of_guests": 6, "booking_date": timezone.now()},
    ]
    for booking in bookings:
        Booking.objects.get_or_create(**booking)
    print("✅ Bookings seeded successfully!")
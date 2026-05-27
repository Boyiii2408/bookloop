import os
import django

# Setup Django Environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'projectsite.settings')
django.setup()

from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from exchange.models import Listing, Request

def seed_database():
    print("--- Cleaning database ---")
    Request.objects.all().delete()
    Listing.objects.all().delete()
    Token.objects.all().delete()
    # Delete non-superusers to prevent conflicts
    User.objects.filter(is_superuser=False).delete()
    
    print("--- Creating user accounts ---")
    
    # 1. Create Tester User
    tester_username = 'tester'
    tester_email = 'tester@university.edu'
    tester_password = 'password123'
    
    tester, created = User.objects.get_or_create(username=tester_username)
    tester.email = tester_email
    tester.set_password(tester_password)
    tester.save()
    
    # Generate the exact static token from the user guidelines
    static_token_key = '2eed7d016361e0536e61b9fc930398234f76e525'
    token = Token.objects.create(user=tester, key=static_token_key)
    print(f"   => Created user '{tester_username}' with static token: {token.key}")
    
    # 2. Create Buyer 1
    buyer1_username = 'jason_chen'
    buyer1, _ = User.objects.get_or_create(username=buyer1_username)
    buyer1.email = 'jchen@university.edu'
    buyer1.set_password('password123')
    buyer1.save()
    Token.objects.create(user=buyer1) # Auto token
    print(f"   => Created demo buyer '{buyer1_username}'")

    # 3. Create Seller 2 (for books listed by others)
    seller2_username = 'sheila_solis'
    seller2, _ = User.objects.get_or_create(username=seller2_username)
    seller2.email = 'ssolis@university.edu'
    seller2.set_password('password123')
    seller2.save()
    Token.objects.create(user=seller2)
    print(f"   => Created demo seller '{seller2_username}'")

    print("--- Seeding textbook listings ---")
    
    # Books owned by Tester
    listings_tester = [
        {
            "title": "Calculus: Early Transcendentals",
            "author": "James Stewart",
            "course_code": "MATH101",
            "price": 45.00,
            "condition": "GOOD",
            "description": "8th Edition. Minimal pencil markings in the first chapter. Includes unused online portal access card! Meet at Science Library.",
        },
        {
            "title": "Introduction to Algorithms",
            "author": "Thomas H. Cormen, Charles E. Leiserson",
            "course_code": "CS102",
            "price": 60.00,
            "condition": "LIKE_NEW",
            "description": "3rd Edition. Completely clean pages, spine is perfect. Required textbook for CS102. Can meet near Engineering Building.",
        },
        {
            "title": "University Physics with Modern Physics",
            "author": "Hugh D. Young, Roger A. Freedman",
            "course_code": "PHYS201",
            "price": 75.00,
            "condition": "FAIR",
            "description": "14th Edition. Some highlightings on pages. Spine has minor water damage but all text is fully legible. Selling cheap because of this.",
        }
    ]

    # Books owned by Sheila (others) so tester can buy them
    listings_sheila = [
        {
            "title": "Organic Chemistry",
            "author": "David Klein",
            "course_code": "CHEM201",
            "price": 55.00,
            "condition": "GOOD",
            "description": "3rd Edition. Very helpful textbook. Has some highlightings on important synthesis charts. Meet in Chemistry Hall lobby.",
        },
        {
            "title": "Introduction to Java Programming and Data Structures",
            "author": "Y. Daniel Liang",
            "course_code": "CS101",
            "price": 40.00,
            "condition": "NEW",
            "description": "12th Comprehensive Edition. Brand new, still in shrink wrap. Selling because I dropped the course. Price non-negotiable.",
        },
        {
            "title": "Microeconomic Theory: Basic Principles and Extensions",
            "author": "Walter Nicholson, Christopher M. Snyder",
            "course_code": "ECON102",
            "price": 35.00,
            "condition": "GOOD",
            "description": "12th Edition. Good condition, no writing. Meet in Business Hall.",
        },
        {
            "title": "Biology: A Global Approach",
            "author": "Neil A. Campbell",
            "course_code": "BIO101",
            "price": 50.00,
            "condition": "LIKE_NEW",
            "description": "11th Edition. Used once or twice. Looks brand new. Selling because I need to buy calculus book.",
        },
        {
            "title": "The C++ Programming Language",
            "author": "Bjarne Stroustrup",
            "course_code": "CS202",
            "price": 30.00,
            "condition": "FAIR",
            "description": "4th Edition. Worn corners, otherwise inside pages are clean. Excellent reference for CS202. Willing to trade for CS102 books.",
        }
    ]

    seeded_listings = []
    
    for book in listings_tester:
        listing = Listing.objects.create(owner=tester, **book)
        seeded_listings.append(listing)
        print(f"   => Seeded Tester book: '{book['title']}'")

    for book in listings_sheila:
        listing = Listing.objects.create(owner=seller2, **book)
        seeded_listings.append(listing)
        print(f"   => Seeded Sheila book: '{book['title']}'")

    print("--- Seeding in-app inquiries (buyer interest requests) ---")
    
    # 1. Buyer 1 expresses interest in Tester's Calculus book
    req1 = Request.objects.create(
        listing=seeded_listings[0], # Tester's Calculus
        requester=buyer1,
        message="Hey Sheila! Oh wait, I mean Tester! I am very interested in this Calculus book. Can we meet near the university library fountain tomorrow around 1 PM? I have $45 cash.",
        status="PENDING"
    )
    print(f"   => Seeded pending request from '{buyer1.username}' on '{seeded_listings[0].title}'")

    # 2. Buyer 1 expresses interest in Tester's Algorithms book (Pre-accepted deal!)
    req2 = Request.objects.create(
        listing=seeded_listings[1], # Tester's Algorithms
        requester=buyer1,
        message="Hello! I need this book urgently for my midterms this week. I can pay the full $60. Let me know when you are free!",
        status="ACCEPTED"
    )
    print(f"   => Seeded accepted deal between '{tester.username}' and '{buyer1.username}' on '{seeded_listings[1].title}'")

    # 3. Tester expresses interest in Sheila's Java Programming book
    req3 = Request.objects.create(
        listing=seeded_listings[4], # Sheila's Java
        requester=tester,
        message="Hi Sheila! I noticed this Java book is brand new. Is it still available? I can meet you tomorrow morning in front of the CS Building lobby.",
        status="PENDING"
    )
    print(f"   => Seeded sent request from '{tester.username}' on '{seeded_listings[4].title}'")

    print("\nSeeding complete! Database is populated with premium realistic textbooks.")

if __name__ == '__main__':
    seed_database()

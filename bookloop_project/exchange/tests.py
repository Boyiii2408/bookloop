from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from rest_framework.authtoken.models import Token
from exchange.models import Listing, Request

class BookLoopAPITests(APITestCase):
    def setUp(self):
        # Create users
        self.seller = User.objects.create_user(username='seller_student', email='seller@edu.com', password='password123')
        self.buyer = User.objects.create_user(username='buyer_student', email='buyer@edu.com', password='password123')
        
        # Create tokens
        self.seller_token = Token.objects.create(user=self.seller)
        self.buyer_token = Token.objects.create(user=self.buyer)
        
        # Create textbook listing
        self.listing = Listing.objects.create(
            title="Calculus Vol 1",
            author="James Stewart",
            course_code="MATH101",
            price=45.00,
            condition="GOOD",
            description="Good condition",
            owner=self.seller
        )

    def test_unauthenticated_api_access(self):
        """
        Verify that accessing protected endpoints without a token returns 401 Unauthorized,
        matching the tutorial guidelines behavior.
        We pass format='json' to bypass the BrowsableAPIRenderer which triggers Python 3.14 copy bugs.
        """
        response = self.client.get('/api/listings/', format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(response.data['detail'], "Authentication credentials were not provided.")

    def test_listings_crud_authenticated(self):
        """
        Verify that authenticated users can list and create textbooks using Token Auth.
        """
        # Force authentication with seller's token
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.seller_token.key)
        
        # 1. GET Listings
        response = self.client.get('/api/listings/', format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], "Calculus Vol 1")

        # 2. POST Listing
        new_listing_data = {
            "title": "Introduction to Java",
            "author": "Y. Daniel Liang",
            "course_code": "CS101",
            "price": 35.00,
            "condition": "NEW",
            "description": "Brand new"
        }
        post_response = self.client.post('/api/listings/', new_listing_data, format='json')
        self.assertEqual(post_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(post_response.data['title'], "Introduction to Java")
        self.assertEqual(post_response.data['owner_username'], "seller_student")

    def test_requests_nested_serialization(self):
        """
        Verify that creating requests works and lists properly, showing the likeness of
        nested serialization (similar to Student-Program relationships).
        """
        # Force authentication with buyer's token
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.buyer_token.key)
        
        # Submit an interested request on Calculus Vol 1
        req_data = {
            "listing": self.listing.id,
            "message": "I'm interested, can we swap?"
        }
        
        response = self.client.post('/api/requests/', req_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['listing_title'], "Calculus Vol 1")
        self.assertEqual(response.data['requester_username'], "buyer_student")
        
        # Verify the request shows up under the listing's nested serializer
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.seller_token.key)
        listing_detail_res = self.client.get(f'/api/listings/{self.listing.id}/', format='json')
        self.assertEqual(listing_detail_res.status_code, status.HTTP_200_OK)
        
        # Ensure requests are nested inside the listing serializer
        self.assertEqual(len(listing_detail_res.data['requests']), 1)
        self.assertEqual(listing_detail_res.data['requests'][0]['requester_username'], "buyer_student")
        self.assertEqual(listing_detail_res.data['requests'][0]['message'], "I'm interested, can we swap?")

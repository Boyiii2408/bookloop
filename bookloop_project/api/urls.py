from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from . import views

urlpatterns = [
    path('register/', views.UserRegisterAPIView.as_view(), name='user-register'),
    path('api-token-auth/', obtain_auth_token, name='api-token-auth'),
    path('listings/', views.ListingListCreateAPIView.as_view(), name='listing-list-create'),
    path('listings/<int:pk>/', views.ListingRetrieveUpdateDestroyAPIView.as_view(), name='listing-detail'),
    path('requests/', views.RequestListCreateAPIView.as_view(), name='request-list-create'),
    path('requests/<int:pk>/', views.RequestRetrieveUpdateDestroyAPIView.as_view(), name='request-detail'),
]

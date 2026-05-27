from django.contrib import admin
from .models import Listing, Request

@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'course_code', 'price', 'condition', 'owner', 'is_active', 'created_at')
    list_filter = ('condition', 'is_active', 'course_code')
    search_fields = ('title', 'author', 'course_code', 'description')

@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ('listing', 'requester', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('message', 'requester__username', 'listing__title')

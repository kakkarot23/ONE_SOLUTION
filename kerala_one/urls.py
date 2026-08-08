from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('api/stats/', views.api_stats, name='api_stats'),
    path('api/flush-all-data/', views.api_flush_data, name='api_flush_data'),
    path('api/register/', views.api_register_user, name='api_register_user'),
    path('api/civic/reports/', views.api_civic_reports, name='api_civic_reports'),
    path('api/civic/update-status/', views.api_update_complaint_status, name='api_update_complaint_status'),
    path('api/civic/upvote/', views.api_upvote_complaint, name='api_upvote_complaint'),
    path('api/tourism/listings/', views.api_tourism_listings, name='api_tourism_listings'),
    path('api/tourism/create/', views.api_create_tourism_listing, name='api_create_tourism_listing'),
    path('api/tourism/book/', views.api_book_listing, name='api_book_listing'),
    path('api/services/providers/', views.api_service_providers, name='api_service_providers'),
    path('api/services/create/', views.api_create_service_provider, name='api_create_service_provider'),
    path('api/services/request/', views.api_request_service, name='api_request_service'),
    path('api/health/blood-requests/', views.api_blood_requests, name='api_blood_requests'),
    path('api/facilities/', views.api_facilities, name='api_facilities'),
    path('api/facilities/create/', views.api_create_facility, name='api_create_facility'),
    path('api/jobs/', views.api_jobs, name='api_jobs'),
    path('api/farm/', views.api_farm_products, name='api_farm_products'),
    path('api/farm/create/', views.api_farm_products, name='api_create_farm_product'),
    path('api/documents/', views.api_documents, name='api_documents'),
    path('api/live-feed/', views.api_live_feed, name='api_live_feed'),
]

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'kerala_one_project.settings')
django.setup()

from kerala_one.models import (
    UserAccount, CivicComplaint, TourismListing, ServiceProvider,
    EmergencyBloodRequest, PublicFacility, JobListing, FarmProduct,
    DocumentVaultItem, LiveActivityFeed
)
import datetime

# 1. User Account
user, _ = UserAccount.objects.get_or_create(
    email='jack@kerala.one',
    defaults={
        'full_name': 'Jack',
        'phone': '1234567890',
        'role': 'CITIZEN',
        'district': 'Ernakulam'
    }
)

# 2. Civic Complaint
CivicComplaint.objects.create(
    ticket_id='KL-JACK01',
    title='Dangerous Pothole on MG Road',
    category='ROADS',
    description='Deep pothole causing traffic slow down near North Railway Station.',
    location_name='MG Road, Ernakulam, Kochi',
    latitude=9.9816,
    longitude=76.2805,
    reporter_name='Jack (Phone: 1234567890)',
    status='PENDING'
)

# 3. Tourism Stay
TourismListing.objects.create(
    title="Jack's Backwater Lake Homestay",
    sector='HOMESTAY',
    location_name='Alleppey Backwaters',
    district='Alappuzha',
    latitude=9.4981,
    longitude=76.3388,
    price_per_night=3200,
    host_name='Jack',
    contact_phone='1234567890',
    description='Traditional Kerala Tharavadu homestay hosted by Jack.'
)

# 4. Service Provider
ServiceProvider.objects.create(
    name='Jack - Master Plumber',
    category='PLUMBER',
    location_name='Kakkanad, Kochi',
    district='Ernakulam',
    hourly_rate=400,
    phone='1234567890',
    bio='Master plumber Jack available for emergency pipe leaks and motor installation.',
    experience_years=8
)

# 5. Emergency Blood SOS
EmergencyBloodRequest.objects.create(
    patient_name='Jack',
    blood_group='O+',
    hospital_name='Kochi Medical Center',
    city='Ernakulam',
    units_needed=2,
    urgency='HIGH',
    contact_person='Jack',
    contact_phone='1234567890'
)

# 6. Public Facility
PublicFacility.objects.create(
    name="Jack's KSEB Fast EV Charging Hub",
    facility_type='EV_CHARGER',
    district='Ernakulam',
    address='Vytila Mobility Hub, Kochi',
    latitude=9.9675,
    longitude=76.3181,
    fee_type='₹18 / kWh',
    details='Maintained by Jack (Phone: 1234567890)'
)

# 7. Job Listing
JobListing.objects.create(
    title='Python Django Developer',
    category='IT / Software',
    company_or_employer='Jack Tech Solutions',
    location='Kakkanad Infopark, Kochi',
    salary_range='₹45,000 / month',
    contact_email_phone='Jack (Phone: 1234567890)',
    description='Hiring Python Django developers for civic platforms.'
)

# 8. Farm Product
FarmProduct.objects.create(
    name='Fresh Organic Tender Coconuts (Elaneer)',
    category='Fruits',
    price_per_unit=40,
    unit='piece',
    farmer_name='Jack',
    location='Aluva, Ernakulam',
    contact_phone='1234567890',
    stock_available=150
)

# 9. Document Vault Item
DocumentVaultItem.objects.create(
    title='Jack Driving License',
    document_type='Driving License',
    doc_number='KL-07-JACK-1234567890',
    expiry_date=datetime.date(2026, 11, 30),
    owner_name='Jack'
)

# 10. Live Feed
LiveActivityFeed.objects.create(
    title='Mock Data Created for Jack',
    description='User Jack (Phone: 1234567890) posted entries across all 8 sectors.',
    category_tag='CIVIC',
    icon_type='user'
)

print("Mock data for Jack (1234567890) created successfully across all sectors!")

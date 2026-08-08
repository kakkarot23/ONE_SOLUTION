from django.db import models
from django.utils import timezone
import uuid

class UserAccount(models.Model):
    ROLE_CHOICES = [
        ('CITIZEN', 'Citizen / Resident'),
        ('OFFICER', 'Government / Authority Officer'),
        ('HOST', 'Tourism / Homestay Host'),
        ('WORKER', 'Service Worker / Professional'),
        ('FARMER', 'Farmer / Agricultural Producer'),
    ]

    full_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='CITIZEN')
    district = models.CharField(max_length=100, default='Ernakulam')
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.full_name} ({self.get_role_display()})"


class CivicComplaint(models.Model):
    CATEGORY_CHOICES = [
        ('ROADS', 'Roads & Potholes'),
        ('LIGHTS', 'Streetlight Failure'),
        ('FLOOD', 'Flooding & Drainage'),
        ('WASTE', 'Waste & Garbage'),
        ('WATER', 'Water Supply Leak'),
        ('POWER', 'Electricity Hazard'),
        ('ANIMALS', 'Stray Animal / Pet Rescue'),
    ]
    
    STATUS_CHOICES = [
        ('PENDING', 'Pending Inspection'),
        ('ASSIGNED', 'Assigned to Officer'),
        ('IN_PROGRESS', 'Work In Progress'),
        ('RESOLVED', 'Resolved with Proof'),
        ('CLOSED', 'Closed'),
    ]

    ticket_id = models.CharField(max_length=20, unique=True, default='')
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='ROADS')
    description = models.TextField()
    location_name = models.CharField(max_length=255)
    latitude = models.FloatField(default=9.9312)
    longitude = models.FloatField(default=76.2673)
    photo_url = models.CharField(max_length=500, blank=True, default='')
    assigned_department = models.CharField(max_length=150, default='Panchayat Civic Works')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    resolution_proof_url = models.CharField(max_length=500, blank=True, default='')
    resolution_notes = models.TextField(blank=True, default='')
    upvotes = models.IntegerField(default=1)
    reporter_name = models.CharField(max_length=100, default='Anonymous Citizen')
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.ticket_id:
            self.ticket_id = f"KL-{uuid.uuid4().hex[:6].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.ticket_id} - {self.title}"


class TourismListing(models.Model):
    SECTOR_CHOICES = [
        ('HOMESTAY', 'Traditional Homestay'),
        ('HOUSEBOAT', 'Backwater Houseboat'),
        ('RESORT', 'Eco Resort / Hill Stay'),
        ('EXPERIENCE', 'Village Tour & Cooking'),
    ]
    
    title = models.CharField(max_length=200)
    sector = models.CharField(max_length=20, choices=SECTOR_CHOICES, default='HOMESTAY')
    location_name = models.CharField(max_length=150)
    district = models.CharField(max_length=100, default='Ernakulam')
    latitude = models.FloatField(default=9.9654)
    longitude = models.FloatField(default=76.2421)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2, default=2500.00)
    rating = models.FloatField(default=5.0)
    reviews_count = models.IntegerField(default=1)
    image_url = models.CharField(max_length=500, default='')
    host_name = models.CharField(max_length=100, default='Kerala Host')
    contact_phone = models.CharField(max_length=20, default='+91 98470 12345')
    is_verified = models.BooleanField(default=True)
    description = models.TextField()
    amenities = models.CharField(max_length=300, default='Free WiFi, AC, Traditional Breakfast, Parking')
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.title} ({self.location_name})"


class TourismBooking(models.Model):
    listing = models.ForeignKey(TourismListing, on_delete=models.CASCADE, related_name='bookings')
    guest_name = models.CharField(max_length=100)
    guest_phone = models.CharField(max_length=20)
    check_in = models.DateField()
    check_out = models.DateField()
    guests_count = models.IntegerField(default=2)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default='CONFIRMED')
    created_at = models.DateTimeField(default=timezone.now)


class ServiceProvider(models.Model):
    CATEGORY_CHOICES = [
        ('COCONUT', 'Coconut Harvest & Climber'),
        ('PLUMBER', 'Plumber'),
        ('ELECTRICIAN', 'Electrician'),
        ('HOME_COOK', 'Traditional Kerala Home Cook'),
        ('SENIOR_CARE', 'Senior Citizen Care Assistant'),
        ('AC_TECH', 'AC / Fridge Technician'),
        ('CARPENTER', 'Carpenter & Woodwork'),
        ('MASON', 'Mason & Repair Worker'),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES)
    location_name = models.CharField(max_length=150)
    district = models.CharField(max_length=100, default='Ernakulam')
    hourly_rate = models.DecimalField(max_digits=8, decimal_places=2, default=350.00)
    rating = models.FloatField(default=5.0)
    phone = models.CharField(max_length=20)
    is_verified = models.BooleanField(default=True)
    experience_years = models.IntegerField(default=3)
    photo_url = models.CharField(max_length=500, default='')
    bio = models.TextField(default='Verified local professional.')
    completed_jobs = models.IntegerField(default=0)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.name} - {self.get_category_display()}"


class ServiceBooking(models.Model):
    provider = models.ForeignKey(ServiceProvider, on_delete=models.CASCADE, related_name='service_requests')
    customer_name = models.CharField(max_length=100)
    customer_phone = models.CharField(max_length=20)
    address = models.CharField(max_length=255)
    scheduled_date = models.CharField(max_length=50, default='As soon as possible')
    issue_details = models.TextField()
    status = models.CharField(max_length=20, default='REQUESTED')
    created_at = models.DateTimeField(default=timezone.now)


class EmergencyBloodRequest(models.Model):
    BLOOD_GROUPS = [
        ('A+', 'A Positive'), ('A-', 'A Negative'),
        ('B+', 'B Positive'), ('B-', 'B Negative'),
        ('O+', 'O Positive'), ('O-', 'O Negative'),
        ('AB+', 'AB Positive'), ('AB-', 'AB Negative'),
    ]

    patient_name = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=5, choices=BLOOD_GROUPS)
    hospital_name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    units_needed = models.IntegerField(default=2)
    urgency = models.CharField(max_length=20, default='HIGH')
    contact_person = models.CharField(max_length=100)
    contact_phone = models.CharField(max_length=20)
    status = models.CharField(max_length=20, default='ACTIVE')
    created_at = models.DateTimeField(default=timezone.now)


class PublicFacility(models.Model):
    FACILITY_TYPES = [
        ('TOILET', 'Public Toilet'),
        ('EV_CHARGER', 'EV Charging Station'),
        ('PARKING', 'Parking Lot'),
        ('WATER', 'Drinking Water Point'),
        ('POLICE', 'Police Station'),
        ('FIRE', 'Fire & Rescue Station'),
        ('ROADSIDE', '24x7 Roadside Assist'),
    ]

    name = models.CharField(max_length=150)
    facility_type = models.CharField(max_length=20, choices=FACILITY_TYPES)
    district = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    latitude = models.FloatField()
    longitude = models.FloatField()
    is_accessible = models.BooleanField(default=True)
    is_24_7 = models.BooleanField(default=True)
    fee_type = models.CharField(max_length=20, default='Free')
    rating = models.FloatField(default=5.0)
    details = models.CharField(max_length=255, default='Registered public facility.')

    def __str__(self):
        return f"{self.get_facility_type_display()} - {self.name}"


class JobListing(models.Model):
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=50, default='Skilled Work')
    company_or_employer = models.CharField(max_length=150)
    location = models.CharField(max_length=100)
    salary_range = models.CharField(max_length=100, default='Negotiable')
    job_type = models.CharField(max_length=50, default='Full-Time')
    contact_email_phone = models.CharField(max_length=100)
    description = models.TextField()
    posted_at = models.DateTimeField(default=timezone.now)


class FarmProduct(models.Model):
    name = models.CharField(max_length=150)
    category = models.CharField(max_length=50, default='Organic Produce')
    price_per_unit = models.DecimalField(max_digits=8, decimal_places=2, default=50.00)
    unit = models.CharField(max_length=20, default='kg')
    farmer_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    contact_phone = models.CharField(max_length=20)
    photo_url = models.CharField(max_length=500, default='')
    stock_available = models.IntegerField(default=100)
    posted_at = models.DateTimeField(default=timezone.now)


class DocumentVaultItem(models.Model):
    title = models.CharField(max_length=150)
    document_type = models.CharField(max_length=50, default='License')
    doc_number = models.CharField(max_length=100)
    expiry_date = models.DateField()
    owner_name = models.CharField(max_length=100, default='Citizen User')
    status_alert = models.CharField(max_length=30, default='VALID')
    created_at = models.DateTimeField(default=timezone.now)


class LiveActivityFeed(models.Model):
    title = models.CharField(max_length=200)
    description = models.CharField(max_length=300)
    category_tag = models.CharField(max_length=50, default='CIVIC')
    timestamp = models.DateTimeField(default=timezone.now)
    icon_type = models.CharField(max_length=30, default='alert')

    class Meta:
        ordering = ['-timestamp']

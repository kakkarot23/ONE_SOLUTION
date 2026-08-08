from django.core.management.base import BaseCommand
from django.utils import timezone
import datetime
from kerala_one.models import (
    CivicComplaint, TourismListing, ServiceProvider,
    EmergencyBloodRequest, PublicFacility, JobListing,
    FarmProduct, DocumentVaultItem, LiveActivityFeed
)

class Command(BaseCommand):
    help = 'Seed initial realistic data for Kerala One Super Platform'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("Starting database seeding for Kerala One..."))

        # Clear old data
        CivicComplaint.objects.all().delete()
        TourismListing.objects.all().delete()
        ServiceProvider.objects.all().delete()
        EmergencyBloodRequest.objects.all().delete()
        PublicFacility.objects.all().delete()
        JobListing.objects.all().delete()
        FarmProduct.objects.all().delete()
        DocumentVaultItem.objects.all().delete()
        LiveActivityFeed.objects.all().delete()

        # 1. Civic Complaints
        c1 = CivicComplaint.objects.create(
            ticket_id="KL-98214A",
            title="Dangerous Deep Pothole on MG Road Junction",
            category="ROADS",
            description="Large pothole near North Railway Station overbridge causing traffic slow down and motorcycle accidents.",
            location_name="MG Road, Ernakulam North, Kochi",
            latitude=9.9816,
            longitude=76.2805,
            photo_url="https://images.unsplash.com/photo-1515162816999-a0c47dc192f7?w=800&auto=format&fit=crop",
            assigned_department="PWD Road Division Kochi",
            status="IN_PROGRESS",
            upvotes=24,
            reporter_name="Rahul Varma"
        )

        c2 = CivicComplaint.objects.create(
            ticket_id="KL-41092B",
            title="Non-functional Streetlights on Beach Road",
            category="LIGHTS",
            description="5 consecutive streetlights out of order since last Tuesday. Dangerous for pedestrians at night.",
            location_name="Kozhikode Beach Promenade, Kozhikode",
            latitude=11.2588,
            longitude=75.7804,
            photo_url="https://images.unsplash.com/photo-1509114397022-ed747cca3f65?w=800&auto=format&fit=crop",
            assigned_department="KSEB Electrical Division 2",
            status="RESOLVED",
            resolution_proof_url="https://images.unsplash.com/photo-1590674899484-d5640e854abe?w=800&auto=format&fit=crop",
            resolution_notes="Replaced LED lamps and repaired line junction box on Friday 4 PM.",
            upvotes=42,
            reporter_name="Anjali K"
        )

        c3 = CivicComplaint.objects.create(
            ticket_id="KL-77631C",
            title="Severe Waterlogging & Blocked Culvert at Kaloor Junction",
            category="FLOOD",
            description="30 cm water accumulation after 1 hour rain due to plastics blocking storm drainage culvert.",
            location_name="Kaloor Metro Station Area, Kochi",
            latitude=9.9988,
            longitude=76.2925,
            photo_url="https://images.unsplash.com/photo-1547683905-f686c993aae5?w=800&auto=format&fit=crop",
            assigned_department="Kochi Corporation Disaster Watch",
            status="PENDING",
            upvotes=18,
            reporter_name="Mathew Joseph"
        )

        c4 = CivicComplaint.objects.create(
            ticket_id="KL-30911D",
            title="Illegal Garbage Dumping & Waste Burning",
            category="WASTE",
            description="Plastic and commercial waste dumped beside canal wall, burning smoke causing respiratory distress.",
            location_name="Kowdiar Avenue, Thiruvananthapuram",
            latitude=8.5241,
            longitude=76.9634,
            photo_url="https://images.unsplash.com/photo-1530587191325-3db32d826c18?w=800&auto=format&fit=crop",
            assigned_department="Suchitwa Mission Trivandrum",
            status="ASSIGNED",
            upvotes=31,
            reporter_name="Dr. S. Nair"
        )

        # 2. Tourism Listings
        TourismListing.objects.create(
            title="Kumarakom Backwater Heritage Homestay",
            sector="HOMESTAY",
            location_name="Kumarakom, Kottayam",
            district="Kottayam",
            latitude=9.6175,
            longitude=76.4301,
            price_per_night=3200.00,
            rating=4.9,
            reviews_count=58,
            image_url="https://images.unsplash.com/photo-1580587771525-78b9dba3b914?w=800&auto=format&fit=crop",
            host_name="Unnikrishnan Menon",
            contact_phone="+91 94471 88822",
            is_verified=True,
            description="150-year-old traditional Kerala Tharavadu with organic garden, traditional Kerala Sadya breakfast, and direct canal canoe access.",
            amenities="Free WiFi, AC, Kerala Breakfast, Canoe Ride, Kitchen Access, Garden"
        )

        TourismListing.objects.create(
            title="Alleppey Royale Premium Houseboat",
            sector="HOUSEBOAT",
            location_name="Punnamada Lake, Alleppey",
            district="Alappuzha",
            latitude=9.4981,
            longitude=76.3388,
            price_per_night=7500.00,
            rating=4.8,
            reviews_count=94,
            image_url="https://images.unsplash.com/photo-1602216056096-3b40cc0c9944?w=800&auto=format&fit=crop",
            host_name="Captain Georgekutty",
            contact_phone="+91 98472 33445",
            is_verified=True,
            description="Full-board luxury AC houseboat cruise through Alleppey backwaters with Karimeen Pollichathu dinner prepared on board.",
            amenities="AC Bedroom, Upper Deck Dining, Chef On Board, TV, Kayak Access"
        )

        TourismListing.objects.create(
            title="Munnar Misty Valley Tea Estate Resort",
            sector="RESORT",
            location_name="Pallivasal, Munnar",
            district="Idukki",
            latitude=10.0889,
            longitude=77.0595,
            price_per_night=4800.00,
            rating=4.7,
            reviews_count=41,
            image_url="https://images.unsplash.com/photo-1544644181-1484b3fdfc62?w=800&auto=format&fit=crop",
            host_name="Ramesh Kumar",
            contact_phone="+91 97450 11223",
            is_verified=True,
            description="Nestled amidst rolling tea plantations with balcony views, campfire area, mountain trekking guides, and fresh tea tasting.",
            amenities="Tea Plantation View, Fireplace, Trekking Guide, Free Breakfast, Heated Water"
        )

        # 3. Service Providers
        ServiceProvider.objects.create(
            name="Sukumaran Nair",
            category="COCONUT",
            location_name="Aluva & Angamaly Region",
            district="Ernakulam",
            hourly_rate=400.00,
            rating=4.9,
            phone="+91 98461 55990",
            is_verified=True,
            experience_years=18,
            photo_url="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&auto=format&fit=crop",
            bio="Professional certified coconut climber with safety harness equipment. Tree cleaning, harvest, and palm pruning.",
            completed_jobs=128
        )

        ServiceProvider.objects.create(
            name="Rajesh V. (QuickPlumb)",
            category="PLUMBER",
            location_name="Kakkanad & Edappally",
            district="Ernakulam",
            hourly_rate=350.00,
            rating=4.8,
            phone="+91 94473 10203",
            is_verified=True,
            experience_years=10,
            photo_url="https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=400&auto=format&fit=crop",
            bio="Master plumber for high-pressure pumps, leak detection, motor installation, and sanitary fitting replacement.",
            completed_jobs=89
        )

        ServiceProvider.objects.create(
            name="Anitha Amma",
            category="HOME_COOK",
            location_name="Palarivattom & Vytila",
            district="Ernakulam",
            hourly_rate=500.00,
            rating=5.0,
            phone="+91 97462 88900",
            is_verified=True,
            experience_years=22,
            photo_url="https://images.unsplash.com/photo-1544005313-94ddf0286df2?w=400&auto=format&fit=crop",
            bio="Expert in traditional Kerala meals, Appam-Stew, Fish Curry, Payasam, and healthy diet home catering for families.",
            completed_jobs=210
        )

        # 4. Emergency Blood Requests
        EmergencyBloodRequest.objects.create(
            patient_name="Saritha P. (Cardiac Surgery)",
            blood_group="O+",
            hospital_name="Government Medical College Hospital",
            city="Thiruvananthapuram",
            units_needed=3,
            urgency="CRITICAL SOS",
            contact_person="Vipin Chandran",
            contact_phone="+91 94470 12399",
            status="ACTIVE"
        )

        EmergencyBloodRequest.objects.create(
            patient_name="Baby of Nivedita",
            blood_group="B-",
            hospital_name="Aster Medcity Hospital",
            city="Kochi",
            units_needed=2,
            urgency="HIGH",
            contact_person="Dr. Manoj Kumar",
            contact_phone="+91 98951 44332",
            status="ACTIVE"
        )

        # 5. Public Facilities
        PublicFacility.objects.create(
            name="KSEB 60kW Fast EV Charging Hub",
            facility_type="EV_CHARGER",
            district="Ernakulam",
            address="Vytila Mobility Hub Complex, Kochi",
            latitude=9.9675,
            longitude=76.3181,
            is_accessible=True,
            is_24_7=True,
            fee_type="₹18 / kWh",
            rating=4.8,
            details="CCS2 & Type 2 chargers. Restroom & coffee kiosk adjacent."
        )

        PublicFacility.objects.create(
            name="Kochi Corporation Modern Public Toilet",
            facility_type="TOILET",
            district="Ernakulam",
            address="Near MG Road Metro Station Gate 2, Kochi",
            latitude=9.9812,
            longitude=76.2801,
            is_accessible=True,
            is_24_7=False,
            fee_type="₹5 Pay & Use",
            rating=4.6,
            details="Fully sanitised modern facility with disabled ramp and baby changing station."
        )

        PublicFacility.objects.create(
            name="Palayam Smart Multi-level Car Parking",
            facility_type="PARKING",
            district="Thiruvananthapuram",
            address="Palayam Market Road, Trivandrum",
            latitude=8.5015,
            longitude=76.9512,
            is_accessible=True,
            is_24_7=True,
            fee_type="₹20 / hour",
            rating=4.7,
            details="250 car capacity with automated sensor slot availability."
        )

        PublicFacility.objects.create(
            name="24x7 Kerala Highway Police SOS Control",
            facility_type="POLICE",
            district="Ernakulam",
            address="NH 66 Bypass Junction, Edappally",
            latitude=10.0261,
            longitude=76.3125,
            is_accessible=True,
            is_24_7=True,
            fee_type="Free Service",
            rating=4.9,
            details="Patrol response team & highway breakdown ambulance station."
        )

        # 6. Jobs
        JobListing.objects.create(
            title="Homestay Operations Manager",
            category="Hospitality",
            company_or_employer="Kerala Backwater Stays Pvt Ltd",
            location="Alleppey / Kumarakom",
            salary_range="₹25,000 - ₹35,000 / month",
            job_type="Full-Time",
            contact_email_phone="+91 94471 20202",
            description="Manage guest check-in, food menu coordination, housekeepers, and local experience booking."
        )

        JobListing.objects.create(
            title="Python Django Web Developer",
            category="IT / Freelance",
            company_or_employer="Infopark Tech Solutions",
            location="Kakkanad, Kochi (Hybrid)",
            salary_range="₹40,000 - ₹65,000 / month",
            job_type="Full-Time",
            contact_email_phone="careers@infoparktech.in",
            description="Develop real-time web portals and REST APIs using Python, Django, and modern JavaScript."
        )

        # 7. Farm Products
        FarmProduct.objects.create(
            name="Fresh Farm Tender Coconuts (Elaneer)",
            category="Tropical Fruits",
            price_per_unit=35.00,
            unit="piece",
            farmer_name="Kora Varghese",
            location="Aluva, Ernakulam",
            contact_phone="+91 98470 77665",
            photo_url="https://images.unsplash.com/photo-1546430498-05c7b929830e?w=600&auto=format&fit=crop",
            stock_available=250
        )

        FarmProduct.objects.create(
            name="Organic Wayanad Black Pepper (Grade A)",
            category="Spices",
            price_per_unit=680.00,
            unit="kg",
            farmer_name="Shaji Thomas",
            location="Meppadi, Wayanad",
            contact_phone="+91 97455 33221",
            photo_url="https://images.unsplash.com/photo-1596040033229-a9821ebd058d?w=600&auto=format&fit=crop",
            stock_available=80
        )

        # 8. Document Vault Items
        today = datetime.date.today()
        DocumentVaultItem.objects.create(
            title="Kerala Driving License",
            document_type="Driving License",
            doc_number="KL-07-2018-004921",
            expiry_date=today + datetime.timedelta(days=22),
            owner_name="Jayesh S.",
            status_alert="EXPIRING_SOON"
        )

        DocumentVaultItem.objects.create(
            title="Car Vehicle Insurance Policy",
            document_type="Insurance",
            doc_number="POL-883921-KL",
            expiry_date=today + datetime.timedelta(days=140),
            owner_name="Jayesh S.",
            status_alert="VALID"
        )

        # 9. Live Feed
        LiveActivityFeed.objects.create(
            title="Pothole Complaint Updated to In-Progress",
            description="PWD Road Division assigned emergency repair crew to MG Road North overbridge.",
            category_tag="CIVIC",
            icon_type="report"
        )

        LiveActivityFeed.objects.create(
            title="🔴 Critical SOS Blood Request Broadcast",
            description="3 Units of O+ Blood needed at Trivandrum Medical College Hospital.",
            category_tag="HEALTH",
            icon_type="heart"
        )

        LiveActivityFeed.objects.create(
            title="Coconut Climber Sukumaran Nair Verified",
            description="Added to Aluva region local service marketplace with 4.9 rating.",
            category_tag="WORKER",
            icon_type="tool"
        )

        self.stdout.write(self.style.SUCCESS("Successfully seeded database for Kerala One platform!"))

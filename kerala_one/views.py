from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
import json
import datetime

from .models import (
    UserAccount, CivicComplaint, TourismListing, TourismBooking,
    ServiceProvider, ServiceBooking, EmergencyBloodRequest,
    PublicFacility, JobListing, FarmProduct, DocumentVaultItem,
    LiveActivityFeed
)

def index_view(request):
    """Main Super-Platform Dashboard View"""
    context = {
        'total_complaints': CivicComplaint.objects.count(),
        'resolved_complaints': CivicComplaint.objects.filter(status='RESOLVED').count(),
        'total_homestays': TourismListing.objects.count(),
        'total_workers': ServiceProvider.objects.count(),
        'active_sos': EmergencyBloodRequest.objects.filter(status='ACTIVE').count(),
        'total_facilities': PublicFacility.objects.count(),
    }
    return render(request, 'index.html', context)


@csrf_exempt
def api_flush_data(request):
    """Purge all mock data so the app runs clean for user data loading"""
    if request.method == 'POST':
        CivicComplaint.objects.all().delete()
        TourismListing.objects.all().delete()
        TourismBooking.objects.all().delete()
        ServiceProvider.objects.all().delete()
        ServiceBooking.objects.all().delete()
        EmergencyBloodRequest.objects.all().delete()
        PublicFacility.objects.all().delete()
        JobListing.objects.all().delete()
        FarmProduct.objects.all().delete()
        DocumentVaultItem.objects.all().delete()
        LiveActivityFeed.objects.all().delete()

        # Add initial clean feed item
        LiveActivityFeed.objects.create(
            title="System Initialization Complete",
            description="All mock data removed. Kerala One is running clean for user registration and data entry.",
            category_tag="CIVIC",
            icon_type="check"
        )

        return JsonResponse({'status': 'success', 'message': 'All mock data successfully purged! Ready for real user registration & data loading.'})


@csrf_exempt
def api_register_user(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            email = data.get('email')
            if UserAccount.objects.filter(email=email).exists():
                user = UserAccount.objects.get(email=email)
                return JsonResponse({'status': 'success', 'message': f'Welcome back, {user.full_name}!', 'user_id': user.id, 'name': user.full_name, 'role': user.role})

            user = UserAccount.objects.create(
                full_name=data.get('full_name'),
                email=email,
                phone=data.get('phone', ''),
                role=data.get('role', 'CITIZEN'),
                district=data.get('district', 'Ernakulam')
            )

            LiveActivityFeed.objects.create(
                title=f"New Citizen Registered: {user.full_name}",
                description=f"Joined as {user.get_role_display()} from {user.district}.",
                category_tag="CIVIC",
                icon_type="user"
            )

            return JsonResponse({'status': 'success', 'message': 'Account registered successfully!', 'user_id': user.id, 'name': user.full_name, 'role': user.role})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


def api_stats(request):
    return JsonResponse({
        'status': 'success',
        'stats': {
            'total_complaints': CivicComplaint.objects.count(),
            'resolved_complaints': CivicComplaint.objects.filter(status='RESOLVED').count(),
            'in_progress': CivicComplaint.objects.filter(status='IN_PROGRESS').count(),
            'total_homestays': TourismListing.objects.count(),
            'total_workers': ServiceProvider.objects.count(),
            'active_sos': EmergencyBloodRequest.objects.filter(status='ACTIVE').count(),
            'facilities_count': PublicFacility.objects.count(),
            'jobs_count': JobListing.objects.count(),
            'farmers_count': FarmProduct.objects.count(),
        }
    })


@csrf_exempt
def api_civic_reports(request):
    if request.method == 'GET':
        category = request.GET.get('category', '')
        qs = CivicComplaint.objects.all().order_by('-created_at')
        if category:
            qs = qs.filter(category=category)
            
        reports = []
        for item in qs:
            reports.append({
                'id': item.id,
                'ticket_id': item.ticket_id,
                'title': item.title,
                'category': item.category,
                'category_display': item.get_category_display(),
                'description': item.description,
                'location_name': item.location_name,
                'latitude': item.latitude,
                'longitude': item.longitude,
                'photo_url': item.photo_url or 'https://images.unsplash.com/photo-1584467735871-8e85353a8413?w=600&auto=format&fit=crop',
                'assigned_department': item.assigned_department,
                'status': item.status,
                'status_display': item.get_status_display(),
                'resolution_proof_url': item.resolution_proof_url,
                'resolution_notes': item.resolution_notes,
                'upvotes': item.upvotes,
                'reporter_name': item.reporter_name,
                'created_at': item.created_at.strftime('%b %d, %Y %I:%M %p'),
            })
        return JsonResponse({'status': 'success', 'reports': reports})

    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            category = data.get('category', 'ROADS')
            
            dept_map = {
                'ROADS': 'PWD Road Maintenance Division',
                'LIGHTS': 'KSEB Electrical Board',
                'FLOOD': 'Disaster Management & Drainage Dept',
                'WASTE': 'Suchitwa Mission & Municipality',
                'WATER': 'Kerala Water Authority (KWA)',
                'POWER': 'KSEB Emergency Response',
                'ANIMALS': 'Animal Welfare Board & Local Body',
            }

            photo = data.get('photo_url', '')
            if not photo:
                photo = 'https://images.unsplash.com/photo-1584467735871-8e85353a8413?w=600&auto=format&fit=crop'

            report = CivicComplaint.objects.create(
                title=data.get('title', 'Civic Issue Reported'),
                category=category,
                description=data.get('description', ''),
                location_name=data.get('location_name', 'GPS Location'),
                latitude=float(data.get('latitude', 9.9312)),
                longitude=float(data.get('longitude', 76.2673)),
                photo_url=photo,
                assigned_department=dept_map.get(category, 'Local Panchayat Office'),
                reporter_name=data.get('reporter_name', 'Citizen User'),
                status='PENDING'
            )

            LiveActivityFeed.objects.create(
                title=f"New Report: {report.title}",
                description=f"Issue logged under {report.get_category_display()} at {report.location_name}.",
                category_tag='CIVIC',
                icon_type='report'
            )

            return JsonResponse({
                'status': 'success',
                'message': 'Report submitted successfully! Ticket ID assigned.',
                'ticket_id': report.ticket_id,
                'report_id': report.id
            })
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@csrf_exempt
def api_update_complaint_status(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            report_id = data.get('report_id')
            new_status = data.get('status')
            resolution_notes = data.get('resolution_notes', 'Action completed by officer.')
            proof_photo = data.get('proof_photo', 'https://images.unsplash.com/photo-1590674899484-d5640e854abe?w=600&auto=format&fit=crop')

            report = CivicComplaint.objects.get(id=report_id)
            report.status = new_status
            if new_status == 'RESOLVED':
                report.resolution_proof_url = proof_photo
                report.resolution_notes = resolution_notes

            report.save()

            LiveActivityFeed.objects.create(
                title=f"Ticket #{report.ticket_id} Status Updated",
                description=f"Complaint '{report.title}' is now marked as {report.get_status_display()}.",
                category_tag='CIVIC',
                icon_type='check'
            )

            return JsonResponse({
                'status': 'success',
                'message': f"Ticket status updated to {report.get_status_display()}",
                'new_status': report.status
            })
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@csrf_exempt
def api_upvote_complaint(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            report = CivicComplaint.objects.get(id=data.get('report_id'))
            report.upvotes += 1
            report.save()
            return JsonResponse({'status': 'success', 'upvotes': report.upvotes})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


def api_tourism_listings(request):
    sector = request.GET.get('sector', '')
    qs = TourismListing.objects.all().order_by('-id')
    if sector:
        qs = qs.filter(sector=sector)

    listings = []
    for item in qs:
        listings.append({
            'id': item.id,
            'title': item.title,
            'sector': item.sector,
            'sector_display': item.get_sector_display(),
            'location_name': item.location_name,
            'district': item.district,
            'latitude': item.latitude,
            'longitude': item.longitude,
            'price_per_night': float(item.price_per_night),
            'rating': item.rating,
            'reviews_count': item.reviews_count,
            'image_url': item.image_url or 'https://images.unsplash.com/photo-1580587771525-78b9dba3b914?w=800&auto=format&fit=crop',
            'host_name': item.host_name,
            'contact_phone': item.contact_phone,
            'is_verified': item.is_verified,
            'description': item.description,
            'amenities': item.amenities.split(', '),
        })
    return JsonResponse({'status': 'success', 'listings': listings})


@csrf_exempt
def api_create_tourism_listing(request):
    """Let users list their real homestays/houseboats"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            img = data.get('image_url', '')
            if not img:
                img = 'https://images.unsplash.com/photo-1580587771525-78b9dba3b914?w=800&auto=format&fit=crop'

            item = TourismListing.objects.create(
                title=data.get('title'),
                sector=data.get('sector', 'HOMESTAY'),
                location_name=data.get('location_name'),
                district=data.get('district', 'Ernakulam'),
                latitude=float(data.get('latitude', 9.9654)),
                longitude=float(data.get('longitude', 76.2421)),
                price_per_night=float(data.get('price_per_night', 2500)),
                host_name=data.get('host_name', 'Verified Host'),
                contact_phone=data.get('contact_phone', '+91 90000 00000'),
                description=data.get('description', ''),
                image_url=img,
                amenities=data.get('amenities', 'Free WiFi, AC, Breakfast, Parking')
            )

            LiveActivityFeed.objects.create(
                title=f"New Tourism Listing: {item.title}",
                description=f"{item.get_sector_display()} listed at {item.location_name} by {item.host_name}.",
                category_tag='TOURISM',
                icon_type='hotel'
            )

            return JsonResponse({'status': 'success', 'message': 'Homestay/Stay listed successfully!', 'listing_id': item.id})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@csrf_exempt
def api_book_listing(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            listing = TourismListing.objects.get(id=data.get('listing_id'))
            check_in = data.get('check_in', str(datetime.date.today()))
            check_out = data.get('check_out', str(datetime.date.today() + datetime.timedelta(days=2)))
            guests = int(data.get('guests_count', 2))

            try:
                d1 = datetime.datetime.strptime(check_in, '%Y-%m-%d').date()
                d2 = datetime.datetime.strptime(check_out, '%Y-%m-%d').date()
                nights = (d2 - d1).days
                if nights <= 0: nights = 1
            except:
                nights = 1

            total = float(listing.price_per_night) * nights

            booking = TourismBooking.objects.create(
                listing=listing,
                guest_name=data.get('guest_name', 'Kerala Traveller'),
                guest_phone=data.get('guest_phone', '+91 99999 11111'),
                check_in=check_in,
                check_out=check_out,
                guests_count=guests,
                total_amount=total,
                status='CONFIRMED'
            )

            LiveActivityFeed.objects.create(
                title=f"New Booking: {listing.title}",
                description=f"Confirmed reservation for {booking.guest_name} ({nights} nights).",
                category_tag='TOURISM',
                icon_type='hotel'
            )

            return JsonResponse({'status': 'success', 'message': 'Booking confirmed instantly!', 'total_amount': total})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


def api_service_providers(request):
    category = request.GET.get('category', '')
    qs = ServiceProvider.objects.all().order_by('-id')
    if category:
        qs = qs.filter(category=category)

    providers = []
    for p in qs:
        providers.append({
            'id': p.id,
            'name': p.name,
            'category': p.category,
            'category_display': p.get_category_display(),
            'location_name': p.location_name,
            'district': p.district,
            'hourly_rate': float(p.hourly_rate),
            'rating': p.rating,
            'phone': p.phone,
            'is_verified': p.is_verified,
            'experience_years': p.experience_years,
            'photo_url': p.photo_url or 'https://images.unsplash.com/photo-1540555700478-4be289fbecef?w=400&auto=format&fit=crop',
            'bio': p.bio,
            'completed_jobs': p.completed_jobs,
        })
    return JsonResponse({'status': 'success', 'providers': providers})


@csrf_exempt
def api_create_service_provider(request):
    """Let skilled workers register as service providers"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            photo = data.get('photo_url', '')
            if not photo:
                photo = 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&auto=format&fit=crop'

            p = ServiceProvider.objects.create(
                name=data.get('name'),
                category=data.get('category', 'PLUMBER'),
                location_name=data.get('location_name'),
                district=data.get('district', 'Ernakulam'),
                hourly_rate=float(data.get('hourly_rate', 350)),
                phone=data.get('phone'),
                experience_years=int(data.get('experience_years', 2)),
                bio=data.get('bio', 'Verified local professional.'),
                photo_url=photo
            )

            LiveActivityFeed.objects.create(
                title=f"New Worker Registered: {p.name}",
                description=f"{p.get_category_display()} joined service marketplace at {p.location_name}.",
                category_tag='WORKER',
                icon_type='tool'
            )

            return JsonResponse({'status': 'success', 'message': 'Worker profile registered successfully!', 'provider_id': p.id})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@csrf_exempt
def api_request_service(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            provider = ServiceProvider.objects.get(id=data.get('provider_id'))

            sb = ServiceBooking.objects.create(
                provider=provider,
                customer_name=data.get('customer_name', 'Local Resident'),
                customer_phone=data.get('customer_phone', '+91 98950 00000'),
                address=data.get('address', 'Kochi Kerala'),
                scheduled_date=data.get('scheduled_date', 'As soon as possible'),
                issue_details=data.get('issue_details', 'Service requested via Kerala One.'),
                status='ACCEPTED'
            )

            LiveActivityFeed.objects.create(
                title=f"Worker Booked: {provider.name}",
                description=f"{provider.get_category_display()} booked by {sb.customer_name}.",
                category_tag='WORKER',
                icon_type='tool'
            )

            return JsonResponse({'status': 'success', 'message': f"Request accepted by {provider.name}! Contact: {provider.phone}"})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@csrf_exempt
def api_blood_requests(request):
    if request.method == 'GET':
        qs = EmergencyBloodRequest.objects.filter(status='ACTIVE').order_by('-created_at')
        requests = []
        for r in qs:
            requests.append({
                'id': r.id,
                'patient_name': r.patient_name,
                'blood_group': r.blood_group,
                'hospital_name': r.hospital_name,
                'city': r.city,
                'units_needed': r.units_needed,
                'urgency': r.urgency,
                'contact_person': r.contact_person,
                'contact_phone': r.contact_phone,
                'created_at': r.created_at.strftime('%b %d, %I:%M %p'),
            })
        return JsonResponse({'status': 'success', 'blood_requests': requests})

    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            br = EmergencyBloodRequest.objects.create(
                patient_name=data.get('patient_name', 'Emergency Patient'),
                blood_group=data.get('blood_group', 'O+'),
                hospital_name=data.get('hospital_name', 'Medical College Hospital'),
                city=data.get('city', 'Ernakulam'),
                units_needed=int(data.get('units_needed', 2)),
                urgency=data.get('urgency', 'CRITICAL SOS'),
                contact_person=data.get('contact_person', 'Family Representative'),
                contact_phone=data.get('contact_phone', '+91 94470 99999'),
                status='ACTIVE'
            )

            LiveActivityFeed.objects.create(
                title=f"🔴 EMERGENCY SOS: {br.blood_group} Needed!",
                description=f"Urgent requirement at {br.hospital_name}, {br.city} ({br.units_needed} units).",
                category_tag='HEALTH',
                icon_type='heart'
            )

            return JsonResponse({'status': 'success', 'message': 'Emergency Blood Broadcast Sent to Nearby Registered Donors!'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


def api_facilities(request):
    facility_type = request.GET.get('facility_type', '')
    qs = PublicFacility.objects.all().order_by('-id')
    if facility_type:
        qs = qs.filter(facility_type=facility_type)

    facilities = []
    for f in qs:
        facilities.append({
            'id': f.id,
            'name': f.name,
            'facility_type': f.facility_type,
            'facility_type_display': f.get_facility_type_display(),
            'district': f.district,
            'address': f.address,
            'latitude': f.latitude,
            'longitude': f.longitude,
            'is_accessible': f.is_accessible,
            'is_24_7': f.is_24_7,
            'fee_type': f.fee_type,
            'rating': f.rating,
            'details': f.details,
        })
    return JsonResponse({'status': 'success', 'facilities': facilities})


@csrf_exempt
def api_create_facility(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            f = PublicFacility.objects.create(
                name=data.get('name'),
                facility_type=data.get('facility_type', 'EV_CHARGER'),
                district=data.get('district', 'Ernakulam'),
                address=data.get('address'),
                latitude=float(data.get('latitude', 9.9312)),
                longitude=float(data.get('longitude', 76.2673)),
                fee_type=data.get('fee_type', 'Free'),
                details=data.get('details', 'Public facility.')
            )
            return JsonResponse({'status': 'success', 'message': 'Public Facility registered!', 'facility_id': f.id})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@csrf_exempt
def api_jobs(request):
    if request.method == 'GET':
        qs = JobListing.objects.all().order_by('-posted_at')
        jobs = []
        for j in qs:
            jobs.append({
                'id': j.id,
                'title': j.title,
                'category': j.category,
                'company_or_employer': j.company_or_employer,
                'location': j.location,
                'salary_range': j.salary_range,
                'job_type': j.job_type,
                'contact_email_phone': j.contact_email_phone,
                'description': j.description,
                'posted_at': j.posted_at.strftime('%b %d, %Y'),
            })
        return JsonResponse({'status': 'success', 'jobs': jobs})
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            j = JobListing.objects.create(
                title=data.get('title'),
                category=data.get('category', 'Skilled Work'),
                company_or_employer=data.get('company_or_employer', 'Local Enterprise'),
                location=data.get('location', 'Kochi'),
                salary_range=data.get('salary_range', 'Negotiable'),
                job_type=data.get('job_type', 'Full-Time'),
                contact_email_phone=data.get('contact_email_phone', '+91 98460 00000'),
                description=data.get('description', '')
            )
            return JsonResponse({'status': 'success', 'message': 'Job posted successfully!', 'job_id': j.id})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@csrf_exempt
def api_farm_products(request):
    if request.method == 'GET':
        qs = FarmProduct.objects.all().order_by('-posted_at')
        products = []
        for p in qs:
            products.append({
                'id': p.id,
                'name': p.name,
                'category': p.category,
                'price_per_unit': float(p.price_per_unit),
                'unit': p.unit,
                'farmer_name': p.farmer_name,
                'location': p.location,
                'contact_phone': p.contact_phone,
                'photo_url': p.photo_url or 'https://images.unsplash.com/photo-1546430498-05c7b929830e?w=400&auto=format&fit=crop',
                'stock_available': p.stock_available,
            })
        return JsonResponse({'status': 'success', 'products': products})
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            photo = data.get('photo_url', '')
            if not photo:
                photo = 'https://images.unsplash.com/photo-1546430498-05c7b929830e?w=400&auto=format&fit=crop'

            p = FarmProduct.objects.create(
                name=data.get('name'),
                category=data.get('category', 'Organic Produce'),
                price_per_unit=float(data.get('price_per_unit', 50)),
                unit=data.get('unit', 'kg'),
                farmer_name=data.get('farmer_name', 'Local Farmer'),
                location=data.get('location', 'Kerala Farm'),
                contact_phone=data.get('contact_phone', '+91 90000 00000'),
                photo_url=photo,
                stock_available=int(data.get('stock_available', 100))
            )

            LiveActivityFeed.objects.create(
                title=f"New Farm Listing: {p.name}",
                description=f"Listed by farmer {p.farmer_name} at ₹{p.price_per_unit}/{p.unit}.",
                category_tag='FARM',
                icon_type='wheat'
            )

            return JsonResponse({'status': 'success', 'message': 'Farm Produce listed successfully!', 'product_id': p.id})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@csrf_exempt
def api_documents(request):
    if request.method == 'GET':
        qs = DocumentVaultItem.objects.all().order_by('expiry_date')
        docs = []
        today = datetime.date.today()
        for d in qs:
            days_left = (d.expiry_date - today).days
            if days_left < 0:
                alert = 'EXPIRED'
            elif days_left <= 30:
                alert = 'EXPIRING_SOON'
            else:
                alert = 'VALID'

            docs.append({
                'id': d.id,
                'title': d.title,
                'document_type': d.document_type,
                'doc_number': d.doc_number,
                'expiry_date': d.expiry_date.strftime('%b %d, %Y'),
                'days_left': days_left,
                'alert': alert,
                'owner_name': d.owner_name,
            })
        return JsonResponse({'status': 'success', 'documents': docs})
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            exp = datetime.datetime.strptime(data.get('expiry_date'), '%Y-%m-%d').date()
            doc = DocumentVaultItem.objects.create(
                title=data.get('title'),
                document_type=data.get('document_type', 'License'),
                doc_number=data.get('doc_number', 'KL-01-2026'),
                expiry_date=exp,
                owner_name=data.get('owner_name', 'Citizen')
            )
            return JsonResponse({'status': 'success', 'message': 'Document added to vault!', 'doc_id': doc.id})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


def api_live_feed(request):
    qs = LiveActivityFeed.objects.all()[:15]
    feed = []
    for item in qs:
        feed.append({
            'id': item.id,
            'title': item.title,
            'description': item.description,
            'category_tag': item.category_tag,
            'icon_type': item.icon_type,
            'time_ago': item.timestamp.strftime('%I:%M %p'),
        })
    return JsonResponse({'status': 'success', 'feed': feed})

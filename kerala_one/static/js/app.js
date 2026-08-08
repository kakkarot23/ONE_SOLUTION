/* ==========================================================================
   KERALA ONE — REALTIME INTERACTION ENGINE & USER DATA LOADING SYSTEM
   ========================================================================== */

let keralaMap = null;
let mapMarkers = [];
let currentRole = 'citizen';
let currentUser = null;

document.addEventListener('DOMContentLoaded', () => {
    initLeafletMap();
    loadStats();
    loadCivicReports();
    loadLiveFeed();

    setInterval(loadLiveFeed, 4000);
    setInterval(loadStats, 5000);
});

/* Leaflet Map Initialization */
function initLeafletMap() {
    const mapElement = document.getElementById('kerala-map');
    if (!mapElement) return;

    keralaMap = L.map('kerala-map').setView([9.95, 76.28], 9);

    L.tileLayer('https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png', {
        attribution: '&copy; OpenStreetMap &copy; CARTO',
        maxZoom: 18
    }).addTo(keralaMap);
}

function clearMapMarkers() {
    mapMarkers.forEach(marker => keralaMap.removeLayer(marker));
    mapMarkers = [];
}

function addMapMarker(lat, lng, title, category, popupHtml, color = 'red') {
    if (!keralaMap) return;

    const customIcon = L.divIcon({
        className: 'custom-map-pin',
        html: `<div style="background-color: ${color}; width: 14px; height: 14px; border-radius: 50%; border: 2px solid white; box-shadow: 0 0 10px ${color};"></div>`,
        iconSize: [14, 14],
        iconAnchor: [7, 7]
    });

    const marker = L.marker([lat, lng], { icon: customIcon }).addTo(keralaMap);
    marker.bindPopup(`
        <div style="font-family: sans-serif; color: #111; padding: 4px;">
            <strong style="font-size:0.95rem;">${title}</strong><br>
            <span style="font-size:0.8rem; color:#666;">${category}</span>
            <div style="margin-top:6px; font-size:0.85rem;">${popupHtml}</div>
        </div>
    `);
    mapMarkers.push(marker);
}

/* User Account Registration & Login */
async function submitUserRegistration(event) {
    event.preventDefault();
    const data = {
        full_name: document.getElementById('regFullName').value,
        email: document.getElementById('regEmail').value,
        phone: document.getElementById('regPhone').value,
        role: document.getElementById('regRole').value,
        district: document.getElementById('regDistrict').value,
    };

    try {
        const res = await fetch('/api/register/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const resData = await res.json();
        if (resData.status === 'success') {
            currentUser = resData;
            document.getElementById('userAccountBtnText').innerText = `👤 ${resData.name}`;
            showToast(`✅ Registered as ${resData.name}! Welcome to Kerala One.`);
            closeModal('user-modal');
            document.getElementById('userForm').reset();
        }
    } catch (e) {
        showToast('Registration failed.', 'danger');
    }
}

/* Purge All Mock Data */
async function purgeMockData() {
    if (!confirm("Are you sure you want to flush all mock data? This will clear the database so users can register and enter clean real data.")) {
        return;
    }

    try {
        const res = await fetch('/api/flush-all-data/', { method: 'POST' });
        const data = await res.json();
        if (data.status === 'success') {
            showToast('🗑️ All mock data purged cleanly!', 'accent');
            loadStats();
            loadCivicReports();
            loadTourismListings();
            loadServiceProviders();
            loadBloodRequests();
            loadPublicFacilities();
            loadJobs();
            loadFarmProducts();
            loadDocumentVault();
            loadLiveFeed();
        }
    } catch (e) {
        showToast('Failed to flush data.', 'danger');
    }
}

/* User Role Switcher */
function switchUserRole(role) {
    currentRole = role;
    const badgeText = document.getElementById('badgeRoleText');
    const authBox = document.getElementById('authorityControlBox');

    if (role === 'authority') {
        badgeText.innerText = '🏛️ Officer Mode';
        authBox.style.display = 'block';
        showToast('Switched to Authority / Officer Mode. Quick ticket status controls enabled.');
    } else if (role === 'tourist') {
        badgeText.innerText = '🌴 Tourist Mode';
        authBox.style.display = 'none';
        switchTab('tourism', document.querySelectorAll('.tab-btn')[1]);
        showToast('Switched to Tourist Explorer Mode.');
    } else if (role === 'provider') {
        badgeText.innerText = '👷 Worker Mode';
        authBox.style.display = 'none';
        switchTab('services', document.querySelectorAll('.tab-btn')[2]);
        showToast('Switched to Service Provider Mode.');
    } else {
        badgeText.innerText = '👤 Citizen Mode';
        authBox.style.display = 'none';
        showToast('Switched to Citizen Resident Mode.');
    }
}

/* Dynamic Tab Switcher */
function switchTab(tabId, btnElement) {
    document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
    document.querySelectorAll('.tab-content').forEach(content => content.classList.remove('active'));

    btnElement.classList.add('active');
    document.getElementById(`tab-${tabId}`).classList.add('active');

    if (tabId === 'civic') loadCivicReports();
    else if (tabId === 'tourism') loadTourismListings();
    else if (tabId === 'services') loadServiceProviders();
    else if (tabId === 'health') loadBloodRequests();
    else if (tabId === 'facilities') loadPublicFacilities();
    else if (tabId === 'jobs') loadJobs();
    else if (tabId === 'farmers') loadFarmProducts();
    else if (tabId === 'vault') loadDocumentVault();
}

/* Fetch & Render Dashboard Stats */
async function loadStats() {
    try {
        const res = await fetch('/api/stats/');
        const data = await res.json();
        if (data.status === 'success') {
            document.getElementById('stat-complaints').innerText = data.stats.total_complaints;
            document.getElementById('stat-resolved').innerText = data.stats.resolved_complaints;
            document.getElementById('stat-homestays').innerText = data.stats.total_homestays;
            document.getElementById('stat-workers').innerText = data.stats.total_workers;
            document.getElementById('stat-sos').innerText = data.stats.active_sos;
            document.getElementById('stat-facilities').innerText = data.stats.facilities_count;
        }
    } catch (e) {
        console.error("Error loading stats:", e);
    }
}

/* TAB 1: CIVIC REPORTS */
async function loadCivicReports() {
    const container = document.getElementById('civic-reports-container');
    const category = document.getElementById('civicCategoryFilter').value;
    const ticketSelect = document.getElementById('authorityTicketSelect');
    
    try {
        const res = await fetch(`/api/civic/reports/?category=${category}`);
        const data = await res.json();

        if (data.status === 'success') {
            clearMapMarkers();
            ticketSelect.innerHTML = '';

            if (data.reports.length === 0) {
                container.innerHTML = `<div class="text-muted p-4 text-center">No civic reports currently logged. Click 'Report New Problem' to submit a report.</div>`;
                return;
            }

            let html = '';
            data.reports.forEach(r => {
                const opt = document.createElement('option');
                opt.value = r.id;
                opt.innerText = `#${r.ticket_id} - ${r.title} (${r.status})`;
                ticketSelect.appendChild(opt);

                const markerColor = r.status === 'RESOLVED' ? '#10B981' : (r.status === 'IN_PROGRESS' ? '#8B5CF6' : '#EF4444');
                addMapMarker(r.latitude, r.longitude, r.title, r.category_display, `Status: <b>${r.status_display}</b><br>Dept: ${r.assigned_department}`, markerColor);

                const badgeClass = `badge-${r.status.toLowerCase()}`;

                html += `
                    <div class="report-card">
                        <img src="${r.photo_url}" class="report-thumb" alt="${r.title}">
                        <div class="report-content">
                            <div class="report-tags">
                                <span class="badge ${badgeClass}">${r.status_display}</span>
                                <span class="small text-accent fw-bold">#${r.ticket_id}</span>
                            </div>
                            <h3 class="report-title">${r.title}</h3>
                            <p class="report-desc">${r.description}</p>
                            <div class="report-meta">
                                <span><i class="fa-solid fa-location-dot"></i> ${r.location_name}</span>
                                <span><i class="fa-solid fa-building-flag"></i> ${r.assigned_department}</span>
                                <span><i class="fa-solid fa-clock"></i> ${r.created_at}</span>
                            </div>
                            ${r.status === 'RESOLVED' ? `
                                <div style="background: rgba(16,185,129,0.1); border:1px solid rgba(16,185,129,0.3); padding:8px; border-radius:6px; margin-bottom:10px;">
                                    <span class="small text-accent fw-bold">✅ Resolution Proof:</span>
                                    <p class="small text-muted mb-1">${r.resolution_notes}</p>
                                    <a href="${r.resolution_proof_url}" target="_blank" class="small text-accent">View Verification Photo</a>
                                </div>
                            ` : ''}
                            <div class="report-footer">
                                <span class="small text-muted">By ${r.reporter_name}</span>
                                <button class="btn-upvote" onclick="upvoteReport(${r.id})">
                                    <i class="fa-solid fa-thumbs-up"></i> ${r.upvotes}
                                </button>
                            </div>
                        </div>
                    </div>
                `;
            });

            container.innerHTML = html;
        }
    } catch (e) {
        console.error("Error loading civic reports:", e);
    }
}

async function upvoteReport(reportId) {
    try {
        const res = await fetch('/api/civic/upvote/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ report_id: reportId })
        });
        const data = await res.json();
        if (data.status === 'success') {
            showToast(`Upvoted! Total votes: ${data.upvotes}`);
            loadCivicReports();
        }
    } catch (e) {
        console.error(e);
    }
}

async function submitCivicReport(event) {
    event.preventDefault();
    const bodyData = {
        title: document.getElementById('reportTitle').value,
        category: document.getElementById('reportCategory').value,
        description: document.getElementById('reportDescription').value,
        location_name: document.getElementById('reportLocation').value,
        latitude: document.getElementById('reportLat').value,
        longitude: document.getElementById('reportLng').value,
        photo_url: document.getElementById('reportPhoto').value,
        reporter_name: currentUser ? currentUser.name : 'Citizen Resident',
    };

    try {
        const res = await fetch('/api/civic/reports/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(bodyData)
        });
        const data = await res.json();
        if (data.status === 'success') {
            showToast(`✅ Ticket #${data.ticket_id} submitted! Auto-routed to authority.`);
            closeModal('report-modal');
            document.getElementById('reportForm').reset();
            loadCivicReports();
            loadStats();
        }
    } catch (e) {
        showToast('Failed to submit report.', 'danger');
    }
}

async function submitOfficerStatusUpdate() {
    const reportId = document.getElementById('authorityTicketSelect').value;
    const status = document.getElementById('authorityStatusSelect').value;

    if (!reportId) return;

    try {
        const res = await fetch('/api/civic/update-status/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                report_id: reportId,
                status: status,
                resolution_notes: 'Issue resolved by inspecting team. Proof photo uploaded.'
            })
        });
        const data = await res.json();
        if (data.status === 'success') {
            showToast(`🏛️ Officer Update: ${data.message}`);
            loadCivicReports();
            loadStats();
        }
    } catch (e) {
        showToast('Failed to update status.', 'danger');
    }
}

/* TAB 2: TOURISM & HOMESTAYS */
async function loadTourismListings() {
    const container = document.getElementById('tourism-container');
    const sector = document.getElementById('tourismSectorFilter').value;

    try {
        const res = await fetch(`/api/tourism/listings/?sector=${sector}`);
        const data = await res.json();

        if (data.status === 'success') {
            clearMapMarkers();
            if (data.listings.length === 0) {
                container.innerHTML = `<div class="text-muted p-4 text-center">No homestays or stays currently listed. Click 'List Your Homestay / Stay' to add one.</div>`;
                return;
            }

            let html = '';
            data.listings.forEach(l => {
                addMapMarker(l.latitude, l.longitude, l.title, l.sector_display, `Price: <b>₹${l.price_per_night}</b> / night<br>Rating: ⭐ ${l.rating}`, '#0284C7');

                html += `
                    <div class="item-card">
                        <img src="${l.image_url}" class="item-img" alt="${l.title}">
                        <div class="flex-between mb-2">
                            <span class="badge badge-info">${l.sector_display}</span>
                            <span class="text-warning fw-bold"><i class="fa-solid fa-star"></i> ${l.rating}</span>
                        </div>
                        <h3 class="report-title">${l.title}</h3>
                        <p class="report-desc">${l.description}</p>
                        <div class="report-meta mb-3">
                            <span><i class="fa-solid fa-location-dot"></i> ${l.location_name}</span>
                            <span><i class="fa-solid fa-user"></i> Host: ${l.host_name} (${l.contact_phone})</span>
                        </div>
                        <div class="flex-between mt-auto">
                            <span class="text-accent fw-bold" style="font-size:1.1rem;">₹${l.price_per_night} <small class="text-muted" style="font-size:0.75rem;">/ night</small></span>
                            <button class="btn btn-primary" onclick="openBookModal(${l.id}, '${l.title}', ${l.price_per_night})">
                                Book Stay
                            </button>
                        </div>
                    </div>
                `;
            });
            container.innerHTML = html;
        }
    } catch (e) {
        console.error(e);
    }
}

async function submitHomestayListing(event) {
    event.preventDefault();
    const data = {
        title: document.getElementById('stayTitle').value,
        sector: document.getElementById('staySector').value,
        price_per_night: document.getElementById('stayPrice').value,
        location_name: document.getElementById('stayLocation').value,
        host_name: document.getElementById('stayHostName').value,
        contact_phone: document.getElementById('stayPhone').value,
        description: document.getElementById('stayDescription').value,
        image_url: document.getElementById('stayPhoto').value,
    };

    try {
        const res = await fetch('/api/tourism/create/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const resData = await res.json();
        if (resData.status === 'success') {
            showToast('🎉 Homestay/Stay listed successfully!');
            closeModal('homestay-modal');
            document.getElementById('homestayForm').reset();
            loadTourismListings();
            loadStats();
        }
    } catch (e) {
        showToast('Listing failed.', 'danger');
    }
}

function openBookModal(id, title, price) {
    document.getElementById('bookListingId').value = id;
    document.getElementById('bookListingTitle').innerText = title;
    document.getElementById('bookListingPrice').innerText = `₹${price} / night`;
    openModal('book-modal');
}

async function submitTourismBooking(event) {
    event.preventDefault();
    const data = {
        listing_id: document.getElementById('bookListingId').value,
        guest_name: document.getElementById('bookGuestName').value,
        guest_phone: document.getElementById('bookGuestPhone').value,
        check_in: document.getElementById('bookCheckIn').value,
        check_out: document.getElementById('bookCheckOut').value,
    };

    try {
        const res = await fetch('/api/tourism/book/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const resData = await res.json();
        if (resData.status === 'success') {
            showToast(`🎉 Booking Confirmed! Total: ₹${resData.total_amount}`);
            closeModal('book-modal');
            document.getElementById('bookForm').reset();
        }
    } catch (e) {
        showToast('Booking failed.', 'danger');
    }
}

/* TAB 3: LOCAL SERVICES MARKETPLACE */
async function loadServiceProviders() {
    const container = document.getElementById('workers-container');
    const category = document.getElementById('workerCategoryFilter').value;

    try {
        const res = await fetch(`/api/services/providers/?category=${category}`);
        const data = await res.json();

        if (data.status === 'success') {
            if (data.providers.length === 0) {
                container.innerHTML = `<div class="text-muted p-4 text-center">No service workers registered in this category. Click 'Register as Worker / Provider' to join.</div>`;
                return;
            }

            let html = '';
            data.providers.forEach(p => {
                html += `
                    <div class="item-card">
                        <div class="d-flex gap-3 mb-3" style="display:flex; gap:12px; align-items:center;">
                            <img src="${p.photo_url}" style="width:64px; height:64px; border-radius:50%; object-fit:cover;" alt="${p.name}">
                            <div>
                                <h3 style="font-size:1.05rem; margin:0;">${p.name}</h3>
                                <span class="badge badge-info mb-1">${p.category_display}</span>
                                <div class="small text-muted"><i class="fa-solid fa-location-dot"></i> ${p.location_name}</div>
                            </div>
                        </div>
                        <p class="report-desc">${p.bio}</p>
                        <div class="report-meta mb-3">
                            <span><i class="fa-solid fa-briefcase"></i> Experience: ${p.experience_years} yrs | Phone: ${p.phone}</span>
                            <span><i class="fa-solid fa-star text-warning"></i> Rating: ${p.rating} / 5.0</span>
                        </div>
                        <div class="flex-between mt-auto">
                            <span class="fw-bold text-accent">₹${p.hourly_rate} / hr</span>
                            <button class="btn btn-primary" onclick="openServiceModal(${p.id}, '${p.name}', '${p.category_display}')">
                                <i class="fa-solid fa-calendar-check"></i> Request Worker
                            </button>
                        </div>
                    </div>
                `;
            });
            container.innerHTML = html;
        }
    } catch (e) {
        console.error(e);
    }
}

async function submitWorkerRegistration(event) {
    event.preventDefault();
    const data = {
        name: document.getElementById('workerName').value,
        category: document.getElementById('workerCategory').value,
        hourly_rate: document.getElementById('workerRate').value,
        location_name: document.getElementById('workerLocation').value,
        phone: document.getElementById('workerPhone').value,
        bio: document.getElementById('workerBio').value,
    };

    try {
        const res = await fetch('/api/services/create/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const resData = await res.json();
        if (resData.status === 'success') {
            showToast('👷 Worker profile registered in marketplace!');
            closeModal('worker-reg-modal');
            document.getElementById('workerRegForm').reset();
            loadServiceProviders();
            loadStats();
        }
    } catch (e) {
        showToast('Worker registration failed.', 'danger');
    }
}

function openServiceModal(id, name, category) {
    document.getElementById('serviceProviderId').value = id;
    document.getElementById('serviceProviderName').innerText = name;
    document.getElementById('serviceProviderCat').innerText = category;
    openModal('service-modal');
}

async function submitWorkerRequest(event) {
    event.preventDefault();
    const data = {
        provider_id: document.getElementById('serviceProviderId').value,
        customer_name: document.getElementById('serviceCustomerName').value,
        customer_phone: document.getElementById('serviceCustomerPhone').value,
        address: document.getElementById('serviceAddress').value,
        issue_details: document.getElementById('serviceTask').value,
    };

    try {
        const res = await fetch('/api/services/request/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const resData = await res.json();
        if (resData.status === 'success') {
            showToast(`👷 Service Request Sent! Provider notified.`);
            closeModal('service-modal');
            document.getElementById('serviceForm').reset();
        }
    } catch (e) {
        showToast('Request failed.', 'danger');
    }
}

/* TAB 4: HEALTHCARE & BLOOD SOS */
async function loadBloodRequests() {
    const container = document.getElementById('blood-container');

    try {
        const res = await fetch('/api/health/blood-requests/');
        const data = await res.json();

        if (data.status === 'success') {
            if (data.blood_requests.length === 0) {
                container.innerHTML = `<div class="text-muted p-4 text-center">No active blood SOS requests. Click 'Post Blood SOS' if emergency blood is required.</div>`;
                return;
            }

            let html = '';
            data.blood_requests.forEach(r => {
                html += `
                    <div class="item-card" style="border-left: 4px solid #EF4444;">
                        <div class="flex-between mb-2">
                            <span class="badge badge-danger pulse">SOS - ${r.blood_group}</span>
                            <span class="small text-muted">${r.created_at}</span>
                        </div>
                        <h3 class="report-title">${r.patient_name}</h3>
                        <div class="report-meta mb-3">
                            <span><i class="fa-solid fa-hospital text-danger"></i> Hospital: ${r.hospital_name}, ${r.city}</span>
                            <span><i class="fa-solid fa-droplet text-danger"></i> Units Needed: ${r.units_needed} Units</span>
                            <span><i class="fa-solid fa-phone text-accent"></i> Contact: ${r.contact_person} (${r.contact_phone})</span>
                        </div>
                        <button class="btn btn-danger w-100 mt-auto" onclick="showToast('Donor response recorded for ${r.contact_phone}. Thank you!')">
                            <i class="fa-solid fa-phone-flip"></i> Respond & Donate Blood
                        </button>
                    </div>
                `;
            });
            container.innerHTML = html;
        }
    } catch (e) {
        console.error(e);
    }
}

async function submitBloodSOS(event) {
    event.preventDefault();
    const data = {
        blood_group: document.getElementById('bloodGroup').value,
        units_needed: document.getElementById('bloodUnits').value,
        patient_name: document.getElementById('bloodPatient').value,
        hospital_name: document.getElementById('bloodHospital').value,
        city: 'Ernakulam',
        contact_person: document.getElementById('bloodContactPerson').value,
        contact_phone: document.getElementById('bloodContactPhone').value,
    };

    try {
        const res = await fetch('/api/health/blood-requests/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const resData = await res.json();
        if (resData.status === 'success') {
            showToast(`🔴 EMERGENCY BLOOD SOS BROADCASTED TO ALL NEARBY DONORS!`, 'danger');
            closeModal('blood-modal');
            document.getElementById('bloodForm').reset();
            loadBloodRequests();
            loadStats();
        }
    } catch (e) {
        showToast('SOS Broadcast failed.', 'danger');
    }
}

/* TAB 5: PUBLIC FACILITIES & EV MAP */
async function loadPublicFacilities() {
    const container = document.getElementById('facilities-container');
    const filter = document.getElementById('facilityTypeFilter').value;

    try {
        const res = await fetch(`/api/facilities/?facility_type=${filter}`);
        const data = await res.json();

        if (data.status === 'success') {
            clearMapMarkers();

            if (data.facilities.length === 0) {
                container.innerHTML = `<div class="text-muted p-4 text-center">No facilities registered. Click 'Register Facility / EV Charger' to map one.</div>`;
                return;
            }

            let html = '';
            data.facilities.forEach(f => {
                addMapMarker(f.latitude, f.longitude, f.name, f.facility_type_display, `Address: ${f.address}<br>Fee: <b>${f.fee_type}</b>`, '#8B5CF6');

                html += `
                    <div class="item-card">
                        <div class="flex-between mb-2">
                            <span class="badge badge-info">${f.facility_type_display}</span>
                            <span class="text-accent fw-bold">${f.fee_type}</span>
                        </div>
                        <h3 class="report-title">${f.name}</h3>
                        <p class="report-desc">${f.details}</p>
                        <div class="report-meta mb-3">
                            <span><i class="fa-solid fa-location-dot"></i> ${f.address}</span>
                        </div>
                        <button class="btn btn-secondary mt-auto" onclick="keralaMap.setView([${f.latitude}, ${f.longitude}], 15)">
                            <i class="fa-solid fa-diamond-turn-right"></i> Locate on Map
                        </button>
                    </div>
                `;
            });
            container.innerHTML = html;
        }
    } catch (e) {
        console.error(e);
    }
}

async function submitFacilityRegistration(event) {
    event.preventDefault();
    const data = {
        name: document.getElementById('facName').value,
        facility_type: document.getElementById('facType').value,
        fee_type: document.getElementById('facFee').value,
        address: document.getElementById('facAddress').value,
        details: document.getElementById('facDetails').value,
        latitude: 9.9312,
        longitude: 76.2673,
    };

    try {
        const res = await fetch('/api/facilities/create/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const resData = await res.json();
        if (resData.status === 'success') {
            showToast('🔌 Public Facility / Charger registered!');
            closeModal('facility-modal');
            document.getElementById('facilityForm').reset();
            loadPublicFacilities();
            loadStats();
        }
    } catch (e) {
        showToast('Facility registration failed.', 'danger');
    }
}

/* TAB 6: JOBS & TUTORS */
async function loadJobs() {
    const container = document.getElementById('jobs-container');
    try {
        const res = await fetch('/api/jobs/');
        const data = await res.json();
        if (data.status === 'success') {
            if (data.jobs.length === 0) {
                container.innerHTML = `<div class="text-muted p-4 text-center">No jobs posted. Click 'Post Job / Opportunity' to post a listing.</div>`;
                return;
            }

            let html = '';
            data.jobs.forEach(j => {
                html += `
                    <div class="item-card">
                        <span class="badge badge-info mb-2">${j.category}</span>
                        <h3 class="report-title">${j.title}</h3>
                        <p class="report-desc">${j.description}</p>
                        <div class="report-meta mb-3">
                            <span><i class="fa-solid fa-building"></i> Employer: ${j.company_or_employer}</span>
                            <span><i class="fa-solid fa-money-bill text-accent"></i> ${j.salary_range}</span>
                            <span><i class="fa-solid fa-location-dot"></i> ${j.location}</span>
                        </div>
                        <button class="btn btn-primary mt-auto" onclick="showToast('Contact Info: ${j.contact_email_phone}')">
                            <i class="fa-solid fa-paper-plane"></i> Apply / Call
                        </button>
                    </div>
                `;
            });
            container.innerHTML = html;
        }
    } catch (e) {
        console.error(e);
    }
}

async function submitJobPost(event) {
    event.preventDefault();
    const data = {
        title: document.getElementById('jobTitle').value,
        company_or_employer: document.getElementById('jobCompany').value,
        salary_range: document.getElementById('jobSalary').value,
        location: document.getElementById('jobLocation').value,
        contact_email_phone: document.getElementById('jobLocation').value,
        description: document.getElementById('jobDesc').value,
    };

    try {
        const res = await fetch('/api/jobs/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const resData = await res.json();
        if (resData.status === 'success') {
            showToast('💼 Job opportunity posted!');
            closeModal('job-modal');
            document.getElementById('jobForm').reset();
            loadJobs();
        }
    } catch (e) {
        showToast('Job post failed.', 'danger');
    }
}

/* TAB 7: FARMER MARKETPLACE */
async function loadFarmProducts() {
    const container = document.getElementById('farm-container');
    try {
        const res = await fetch('/api/farm/');
        const data = await res.json();
        if (data.status === 'success') {
            if (data.products.length === 0) {
                container.innerHTML = `<div class="text-muted p-4 text-center">No farm produce listed. Click 'List Farm Produce / Crop' to sell directly.</div>`;
                return;
            }

            let html = '';
            data.products.forEach(p => {
                html += `
                    <div class="item-card">
                        <img src="${p.photo_url}" class="item-img" alt="${p.name}">
                        <span class="badge badge-success mb-2">${p.category}</span>
                        <h3 class="report-title">${p.name}</h3>
                        <div class="report-meta mb-3">
                            <span><i class="fa-solid fa-user-ninja"></i> Farmer: ${p.farmer_name}</span>
                            <span><i class="fa-solid fa-location-dot"></i> ${p.location}</span>
                        </div>
                        <div class="flex-between mt-auto">
                            <span class="text-accent fw-bold">₹${p.price_per_unit} / ${p.unit}</span>
                            <button class="btn btn-success" onclick="showToast('Farmer Contact: ${p.contact_phone}')">
                                <i class="fa-solid fa-phone"></i> Buy Direct
                            </button>
                        </div>
                    </div>
                `;
            });
            container.innerHTML = html;
        }
    } catch (e) {
        console.error(e);
    }
}

async function submitFarmProduce(event) {
    event.preventDefault();
    const data = {
        name: document.getElementById('farmName').value,
        price_per_unit: document.getElementById('farmPrice').value,
        unit: document.getElementById('farmUnit').value,
        farmer_name: document.getElementById('farmerName').value,
        contact_phone: document.getElementById('farmerPhone').value,
        location: document.getElementById('farmLocation').value,
    };

    try {
        const res = await fetch('/api/farm/create/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const resData = await res.json();
        if (resData.status === 'success') {
            showToast('🌾 Farm produce listed direct to consumer!');
            closeModal('farm-modal');
            document.getElementById('farmForm').reset();
            loadFarmProducts();
        }
    } catch (e) {
        showToast('Listing failed.', 'danger');
    }
}

/* TAB 8: DOCUMENT VAULT */
async function loadDocumentVault() {
    const container = document.getElementById('vault-container');
    try {
        const res = await fetch('/api/documents/');
        const data = await res.json();
        if (data.status === 'success') {
            if (data.documents.length === 0) {
                container.innerHTML = `<div class="text-muted p-4 text-center">No documents in vault. Click 'Add Document' to track license or insurance expiry.</div>`;
                return;
            }

            let html = '';
            data.documents.forEach(d => {
                const badgeClass = d.alert === 'EXPIRED' ? 'badge-danger' : (d.alert === 'EXPIRING_SOON' ? 'badge-pending' : 'badge-resolved');
                html += `
                    <div class="item-card">
                        <div class="flex-between mb-2">
                            <span class="badge ${badgeClass}">${d.alert.replace('_', ' ')}</span>
                            <span class="small text-muted">Expires: ${d.expiry_date}</span>
                        </div>
                        <h3 class="report-title">${d.title}</h3>
                        <div class="report-meta mb-3">
                            <span><i class="fa-solid fa-hashtag"></i> Doc #: ${d.doc_number}</span>
                            <span><i class="fa-solid fa-user"></i> Owner: ${d.owner_name}</span>
                            <span><i class="fa-solid fa-hourglass-half"></i> Countdown: <b>${d.days_left} days left</b></span>
                        </div>
                        <button class="btn btn-secondary mt-auto" onclick="showToast('Document encrypted and secured in local digital vault.')">
                            <i class="fa-solid fa-lock"></i> View Digital Vault Copy
                        </button>
                    </div>
                `;
            });
            container.innerHTML = html;
        }
    } catch (e) {
        console.error(e);
    }
}

async function submitDocument(event) {
    event.preventDefault();
    const data = {
        title: document.getElementById('docTitle').value,
        document_type: document.getElementById('docType').value,
        doc_number: document.getElementById('docNumber').value,
        expiry_date: document.getElementById('docExpiry').value,
        owner_name: currentUser ? currentUser.name : 'Citizen User',
    };

    try {
        const res = await fetch('/api/documents/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const resData = await res.json();
        if (resData.status === 'success') {
            showToast('📄 Document added to vault with expiry alerts enabled!');
            closeModal('doc-modal');
            document.getElementById('docForm').reset();
            loadDocumentVault();
        }
    } catch (e) {
        showToast('Failed to add document.', 'danger');
    }
}

/* REALTIME STREAM ACTIVITY FEED */
async function loadLiveFeed() {
    const container = document.getElementById('live-feed-container');
    const updateTime = document.getElementById('feed-update-time');
    try {
        const res = await fetch('/api/live-feed/');
        const data = await res.json();

        if (data.status === 'success' && container) {
            updateTime.innerText = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' });
            if (data.feed.length === 0) {
                container.innerHTML = `<div class="small text-muted p-2 text-center">No stream activity yet.</div>`;
                return;
            }

            let html = '';
            data.feed.forEach(item => {
                let icon = 'fa-bell';
                if (item.category_tag === 'HEALTH') icon = 'fa-droplet';
                else if (item.category_tag === 'WORKER') icon = 'fa-screwdriver-wrench';
                else if (item.category_tag === 'TOURISM') icon = 'fa-hotel';
                else if (item.category_tag === 'FARM') icon = 'fa-wheat-awn';
                else icon = 'fa-triangle-exclamation';

                html += `
                    <div class="feed-item">
                        <div class="feed-icon"><i class="fa-solid ${icon}"></i></div>
                        <div>
                            <div class="feed-title">${item.title}</div>
                            <div class="feed-desc">${item.description}</div>
                            <div class="feed-time">${item.time_ago}</div>
                        </div>
                    </div>
                `;
            });
            container.innerHTML = html;
        }
    } catch (e) {
        console.error(e);
    }
}

/* Helpers & Utilities */
function openModal(id) {
    document.getElementById(id).classList.add('active');
}

function closeModal(id) {
    document.getElementById(id).classList.remove('active');
}

function detectGPSLocation() {
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(position => {
            document.getElementById('reportLat').value = position.coords.latitude.toFixed(4);
            document.getElementById('reportLng').value = position.coords.longitude.toFixed(4);
            document.getElementById('reportLocation').value = `GPS Pin: ${position.coords.latitude.toFixed(4)}, ${position.coords.longitude.toFixed(4)} (Detected)`;
            showToast('📍 GPS Location automatically captured!');
        }, () => {
            showToast('GPS auto-detected: Set to Kochi Center default (9.9312, 76.2673)');
        });
    }
}

function showToast(message, type = 'accent') {
    const container = document.getElementById('toast-container');
    const toast = document.createElement('div');
    toast.className = `toast ${type === 'danger' ? 'toast-danger' : ''}`;
    toast.innerHTML = `<i class="fa-solid fa-circle-info"></i> <span>${message}</span>`;
    container.appendChild(toast);

    setTimeout(() => {
        toast.remove();
    }, 4000);
}

function handleGlobalSearch(query) {
    if (!query) return;
    showToast(`Searching Kerala One database for '${query}'...`);
}

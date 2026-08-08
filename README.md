# 🌴 KERALA ONE — Citizen Super-Platform & Realtime Civic Portal

> **A Unified Digital Infrastructure & Real-Time Civic Engagement System for Kerala**

![Kerala One Homepage Banner](screenshots/kerala_one_home_1786209551287.png)

---

## 📌 Overview

**Kerala One** is a full-featured, real-time web super-platform built with Python and Django. It solves real civic, emergency, and marketplace problems in Kerala by unifying 8 major citizen sectors into a single, cohesive user experience with a real-time interactive map, status tracking lifecycle, and emergency alert network.

---

## 🖼️ Interface Screenshots

### 1. Super-Platform Dashboard & Real-Time Leaflet Map
![Main Dashboard Interface](screenshots/kerala_one_home_1786209551287.png)

### 2. Live Civic Problem Reporting & Auto-GPS Location
![Civic Ticket Submitted](screenshots/ticket_submitted_1786209667794.png)

### 3. Officer Command Panel (Authority Mode)
![Authority Officer Mode](screenshots/officer_mode_active_1786209692271.png)

### 4. Real-time Status Tracker & Resolution Proof Verification
![Ticket Resolution Proof](screenshots/submitted_report_view_1786210815779.png)

### 5. Multi-Sector Data View & Mock Data for User Jack (`1234567890`)
![Jack Mock Data Verification](screenshots/jack_civic_complaint_1786211017047.png)

---

## ⭐ Core Modules & Services

1. 🏛️ **Civic & Road Watch**:
   - Report Potholes, Streetlight Failures, Waterlogging/Flooding, Waste Dumping, Water Pipeline Leaks, and Electrical Hazards.
   - Auto GPS location pickup, photo upload preview, ticket ID generation (e.g. `#KL-99DA95`), and upvote counter.
   - Real-time status lifecycle: `Pending Inspection` → `Assigned to Officer` → `In Progress` → `Resolved with Proof Photo`.

2. 🏖️ **Kerala Tourism, Homestays & Backwaters**:
   - List and book verified Tharavadu homestays in Kumarakom, AC houseboats in Alleppey backwaters, tea estate resorts in Munnar, and heritage tours.
   - Instant booking drawer with auto price calculation.

3. 👷 **Verified Local Services & Workers Marketplace**:
   - Book certified coconut climbers (safety harness equipped), plumbers, electricians, traditional Kerala home cooks, and senior care assistants.
   - Direct address and task dispatch.

4. 🏥 **Healthcare & Emergency Blood Network**:
   - Real-time emergency blood SOS broadcasting (`O+`, `B-`, `A+`) to nearby registered donors at hospitals across Trivandrum, Ernakulam, and Kozhikode.

5. 🔌 **Facilities & EV Map (Kerala EV & Utility Finder)**:
   - Real-time map pins for 60kW KSEB fast EV chargers, clean public toilets with accessibility, multi-level parking lots, and 24x7 police patrol stations.

6. 💼 **Jobs & Home Tutors Marketplace**:
   - Skilled labor jobs, hospitality management, software development, and home tutoring opportunities.

7. 🌾 **Farmer & Coconut Direct Marketplace**:
   - Direct farm-to-consumer sales of tender coconuts, Wayanad Grade-A black pepper, Kuttanad Matta rice, and organic plantains.

8. 📄 **Document Vault & Expiry Reminders**:
   - Secure digital vault for Driving Licenses, Vehicle Insurance, Pollution Certificates, and Passports with countdown expiry alerts.

---

## 🛠️ Technology Stack

- **Backend**: Python 3.14, Django 5.2 (Django ORM, Session authentication)
- **Frontend**: HTML5, Vanilla JavaScript (ES6 AJAX Fetch, DOM Engine)
- **Styling**: Vanilla CSS (Custom Glassmorphic Dark Design System, Responsive Grid System)
- **Maps Engine**: Leaflet.js with Carto Dark Tile Layer
- **Icons & Typography**: FontAwesome 6, Google Fonts (*Outfit* & *Plus Jakarta Sans*)
- **Database**: SQLite3

---

## 🚀 How to Run Locally

### Prerequisites
- Python 3.10+
- Django (`pip install django`)

### Steps
1. **Clone the repository**:
   ```bash
   git clone https://github.com/kakkarot23/ONE_SOLUTION.git
   cd ONE_SOLUTION
   ```

2. **Run database migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **(Optional) Seed mock data**:
   ```bash
   python create_jack_data.py
   ```

4. **Start the Django development server**:
   ```bash
   python manage.py runserver 8080
   ```

5. **Open in browser**:
   Navigate to [http://127.0.0.1:8080/](http://127.0.0.1:8080/)

---

## 📜 License
This project is open-source under the MIT License.

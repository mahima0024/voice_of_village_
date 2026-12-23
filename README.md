# VOICE OF VILLAGE – Smart Rural Development System

## Included
Nine connected Flask pages, MySQL storage, English/Tamil/Hindi language switch on every page, Tamil browser speech input, rule-based category suggestion (no ML), GPS coordinates and an interactive OpenStreetMap complaint map, service finder, tracking, admin status updates, voting and awareness centre.

## First-time setup (Windows)
1. Install Python 3.10+ and MySQL Server / MySQL Workbench.
2. Open `schema.sql` in MySQL Workbench and execute it.
3. Open `START.bat` in Notepad and set `DB_PASSWORD` to your MySQL root password.
4. Double-click `START.bat`. It installs requirements, starts Flask and opens http://127.0.0.1:5000.

## Important limitations / deployment notes
- Tamil speech recognition uses the browser Web Speech API and depends on browser support and network/service availability. It is not a custom ML model.
- GPS requires user permission and usually works on localhost or HTTPS. Complaint pins appear only after a complaint is submitted with coordinates.
- The map uses Leaflet + OpenStreetMap tiles and needs internet access.
- Uploads are restricted to common image/document/audio/video formats (25 MB), not literally every possible file format.
- Service provider phone numbers are sample placeholders. Replace with verified contacts.
- Admin route is a demonstration and is NOT authenticated. Add secure admin login, CSRF protection, validation, malware scanning, HTTPS, backups and privacy controls before public deployment.
- For public hosting use a Python-capable host and managed MySQL; GitHub Pages cannot run Flask/MySQL.

# Privacy Policy — ParcelSheet (Google Sheets Add-on)

*Last updated: December 22, 2026*  
*Developer: SlateDesk*

## 1. Zero Cloud Storage of Your Spreadsheet Data
ParcelSheet operates directly inside your Google Sheet using Google Apps Script (`spreadsheets.currentonly` scope — access is restricted strictly to the active spreadsheet you open the add-on inside). SlateDesk operates **no backend server** and never stores, logs, sells, or shares your spreadsheet contents, APNs, owner lookups, or generated PDFs.

## 2. External Public GIS & Basemap Requests
When you run a parcel lookup, ParcelSheet sends only the APN/County or street address you selected directly to:
- Authoritative public state/county ArcGIS REST parcel servers (25 built-in statewide endpoints or a county ArcGIS URL you explicitly configure).
- US Census Bureau Public Geocoder (`geocoding.geo.census.gov`) when looking up by street address.
- Esri World Imagery / World Street Map (`server.arcgisonline.com`) when rendering aerial or street basemap exhibits.

PDF generation runs **100% locally in your browser** using your sidebar canvas.

## 3. Optional Pro License Verification
If you activate an optional **ParcelSheet Pro** license key, ParcelSheet validates your license key directly against **Lemon Squeezy** (`api.lemonsqueezy.com`), our Merchant of Record. No spreadsheet data is ever sent to Lemon Squeezy.

## 4. Google API Services User Data Policy
ParcelSheet's use and transfer of information received from Google APIs adheres strictly to the [Google API Services User Data Policy](https://developers.google.com/terms/api-services-user-data-policy), including the Limited Use requirements.

## 5. Contact & Support
Questions, county requests, or privacy inquiries: https://github.com/PRGROW/prgrow-marketplace-docs/issues

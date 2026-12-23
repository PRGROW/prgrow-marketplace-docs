# Privacy Policy — ParcelSheet & ParcelSheet Pro

*Last updated: December 22, 2026*  
*Developer: SlateDesk*

## 1. 100% Local Processing — Zero Cloud Storage
**ParcelSheet Pro** (Chrome & Microsoft Edge Side Panel Extension) and **ParcelSheet** (Google Sheets Add-on) operate with **zero developer backend servers**. SlateDesk never collects, transmits, logs, stores, sells, or shares your APNs, line lists, spreadsheets, or generated PDFs.

## 2. Browser Extension Permissions (`ParcelSheet Pro`)
- `debugger` & `tabs`: Used strictly while you run a batch to open the official public county CAD/assessor webpage in a background tab and call Chromium's native `Page.printToPDF` / `Page.captureScreenshot` APIs. The debugger detaches and closes the temporary tab immediately after each batch.
- `<all_urls>`: Required to query official public state/county ArcGIS parcel servers and county assessor websites across US counties. Requests occur only when triggered by the user.
- `downloads` & `storage`: Used solely to save merged PDFs/CSVs to your Downloads folder and persist your saved county URL templates locally in `chrome.storage.local`.

## 3. External Public GIS & County Websites
Lookups communicate directly from your browser with public state/county ArcGIS REST parcel layers, US Census TIGERweb, Esri basemaps, and official public county CAD portals. All PDF merging runs locally in your browser using MIT-licensed `pdf-lib`.

## 4. Pro Subscriptions (ExtensionPay & Stripe)
Optional Pro subscriptions are processed directly by **ExtensionPay** and **Stripe**. SlateDesk never receives payment card information, and zero parcel or spreadsheet data is sent to billing providers.

## 5. Contact & Support
Questions or privacy inquiries: https://github.com/PRGROW/prgrow-marketplace-docs/issues

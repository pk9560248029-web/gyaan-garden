# Gyaan Garden — Where Knowledge Grows

Brand kit, product rules and business documents for **Gyaan Garden**, a store of
printable educational worksheets (PDF) for children aged 2–7, for parents and teachers.

This folder holds files, not code. The current paid PDFs (Final_PDFs) are on GitHub (decision 5 Dec 2026). Free samples, archived
paid versions and drafts stay local (see `.gitignore`).

## Start here
0. **MASTER INSTRUCTION (highest priority)** — `01_Brand/Brand_Guidelines/Gyaan_Garden_Master_PDF_Instruction.md`
   Read this first for every PDF. Where it differs from the files below, the Master Instruction wins (the guides below already follow it).
   Master palette: Deep Green #2F5D3A · Mustard #D9A441 · Cream #F5EFE0 · White #FFFFFF · Black #000000
   (Mustard: shapes and accents only, not text — 2.2 : 1 on white.)
1. **Brand Guidelines v3.5** — `01_Brand/Brand_Guidelines/Gyaan_Garden_Brand_Guidelines_v3.5.pdf`
   (Master palette, logos, text colour rule, fonts incl. Hindi, Garden Friends style + mascot Ankur,
   FREE SAMPLE ribbon, PREVIEW mark, approval to sell)
2. **PDF Product Guide v1.3** — `03_Products/Templates/Gyaan_Garden_PDF_Product_Guide_v1.3.pdf`
   (page setup, sizes by age, every worksheet type, pre-writing lanes for age 2, export,
   listing images, quality checklist, free samples & approval to sell)
3. **Terms page** — `04_Business/Legal_and_Terms/02_PDF_Terms_Page.txt` (last page of every PDF)
4. **PDF QUALITY AUDIT (required before selling)** — `01_Brand/Brand_Guidelines/Gyaan_Garden_PDF_Quality_Audit_Checklist.md`
   Every finished PDF must pass this page-by-page audit (scores, issue table, fixes re-checked, one final status).
   Only a PDF marked **APPROVED** goes on sale. Update the product details (product, age, paper size) for each review.

5. **SELLING (after APPROVED)** — `04_Business/Launch_Checklist.md`
   Upload the zip (A4 + US Letter), listing text, Instamojo settings, test purchase, Instagram posts.

Older versions (Brand Guidelines v3.2–v3.4, Product Guide v1–v1.2, original SVG logos) are in `99_Archive/`.

## Folder structure
```
01_Brand/
  Brand_Guidelines/      Guidelines PDF + Source/ (HTML used to make the PDF)
  Fonts/                 Baloo 2, Nunito, Andika (+ SIL OFL licence files)
  Icons/                 Small icons for the Terms page (heart, tick, cross, sprout)
  Logos/                 SVG_Vector, PNG_White_Background, PNG_Transparent,
                         Black_and_White, Icon_and_Favicon
02_Marketing/
  Etsy/<product>/                   Etsy listing images + Listing_Text.md
  Website/<product>/                Website product images + Listing_Text.md (Instamojo)
  Website/Instamojo_Store/          Store setup record, page texts, kids theme script (Store → Scripts)
  Instagram/                        Instagram_Guide.md (profile, captions, posting order) + Ads_Guide.md (ad log, rules)
  Instagram/<product>/              Ad images (feed 1080×1350 + story 1080×1920), Instagram_Ad_Copy.md, Source/
  Video/<product>_Reel/             All reels for a product (organic + Hindi ad reels): MP4s, Source/ scripts, voiceover scripts
  Freebie_and_Email_List.md         Giving away free samples, email list rules
  Product_Mockups/                  General mockup templates (shared by all products), see README
  Reference/Competitor_Listings/    Other sellers' images: reference only, never on GitHub
03_Products/
  Illustrations/colour/  "Garden Friends" illustrations (gg-<name>.svg), Gyaan Garden house style
  Illustrations/outline/ Same set as outlines for colouring pages
  Illustrations/garden_friends.py   Drawing library + style rules; place(name, cx, cy, size) in mm
  Syllabus/              Syllabus_Age_2.txt (31 learning areas, 12-month plan) + Product_Roadmap.md (status of every pack)
  Templates/             PDF Product Guide + Source/
  Age_<n>/<Product>/     One folder per product, e.g. Age_2/Line_Tracing/
    Source/              Current build scripts + fonts only (old drafts go to 99_Archive)
    Final_PDFs/          ONLY the current version of each PDF/zip, on GitHub (older versions go to 99_Archive, local)
    Audit_Report_<product>_v<n>.md   Latest quality audit only
    Mockups/             Page previews and mockups for this product
  Freebies/<Product>_Sample/        Free sample PDFs, e.g. Freebies/Line_Tracing_Sample/
                         (local only, not on GitHub)
04_Business/
  Legal_and_Terms/       Terms of use, PDF terms page, refund, privacy,
                         copyright snippets, clipart & font licence tracker
  Launch_Checklist.md    Every step from APPROVED PDF to live product + test purchase
  Pricing_Guide.md       Prices (India ₹ / international $), discounts, bundles
  Selling_Platforms_and_Payments.md   Instamojo, Etsy, Gumroad, Payhip, Topmate, SuperProfile; tax records
  Customer_Support_Templates.md       Ready replies (missing file, sizes, refunds, sharing) + refunds log
  Website_and_Domain_Plan.md          Make www.gyaangarden.com and /terms work (still a parked page)
  Backup_Final_PDFs.md   Keep 2 private backups of paid PDFs and free samples
99_Archive/              Old versions. Never delete, never overwrite: move here instead.
  Brand_Guidelines_v3.2/, v3.3/, v3.4/
  PDF_Product_Guide_v1/, v1.1/, v1.2/
  Logos_SVG_before_optimising_2026-12-03/
  Age_2_Example_Area_2026-12-03/
  Illustrations_v1_generic_2026-12-03/   Old generic illustration set (replaced by Garden Friends)
  Line_Tracing_Final_PDFs_v1-v3_2026-12-03/   Pre-Writing Lines v1–v3 PDFs + zips
  Line_Tracing_Source_Drafts_2026-12-03/      Old drafts, previews, build scripts v1–v3
  Line_Tracing_Audit_Report_v1_2026-12-03/    First audit report
  Freebies_Line_Tracing_Sample_v1/v2, Listing_Images_Pre-Writing_Lines_v3pages_2026-12-03/
```

## Quick rules
- Every product in **A4 and US Letter**; tracing products also in **3-line and 4-line**.
- Fonts: **Baloo 2** headings · **Nunito** instructions · **Andika** letters children read ·
  **Baloo 2** for all Hindi.
- Colours: **Deep Green #2F5D3A** · **Mustard #D9A441** · **Cream #F5EFE0** · White · Black. Activity pages stay white.
- Text only in **Deep Green**, **Black** or **Grey #6B6B6B**. Never text in Mustard.
- Footer on every activity page: B&W logo 28 mm + `© 2026 Gyaan Garden · For personal & single-classroom use only`
  (update the year each January).
- File names: `gg-<category>-<topic>-<age>-<size>[-<lines>]-v<n>.pdf`
- New version = new file (`v2`); the old one goes to `99_Archive/`.
- Log every font, clipart or mockup in `04_Business/Legal_and_Terms/06_Clipart_and_Font_License_Tracker.csv`.
- Stores get the **zip with both sizes**, never one PDF. Back up every APPROVED file (`04_Business/Backup_Final_PDFs.md`).
- Website and ads may add playful accents (Sun Yellow #FFC928, Leaf Green #78B82A) to the master palette; PDFs use the master palette only.
- Older brand notes (Brand Guidelines v3.2, the Claude brand skill) list Primary Green #18552E and Accent Yellow #FFC928 as main colours: that palette is **replaced** by the master palette above.
- The store theme loads the logo and illustrations from this public repo (via jsDelivr): don't rename or move the files listed in `02_Marketing/Website/Instamojo_Store/README.md`.

## Contact
www.gyaangarden.com · hello.gyaangarden@gmail.com · Instagram @gyaangarden · Pinterest gyaangarden · Facebook Gyaan Garden

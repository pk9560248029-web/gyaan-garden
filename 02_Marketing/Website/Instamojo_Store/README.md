# Instamojo store: setup record

Store: https://gyaangarden.myinstamojo.com (theme: **Cipher**)
Payment link: https://www.instamojo.com/@gyaangarden
Last checked: 5 Dec 2026. Everything below is live. If Instamojo is reset or the theme changes, rebuild it from this file.

## Products on sale
| Product | Price | Page |
|---|---|---|
| Pre-Writing Lines (Age 2) | ₹99 (MRP ₹299) | /product/pre-writing-lines-tracing-workbook-age-2/ |
| Christmas Activity Pack (Age 2) | ₹49 (was ₹79 until 6 Dec 2026; Pankaj to change on Instamojo) | /product/christmas-activity-pack-toddlers-age-2/ |

New products: upload images one at a time (or check the order after uploading): several at once finish in random order.

## 1. Store details (Store → Profile)
| Field | Value |
|---|---|
| Store name | Gyaan Garden |
| Email | hello.gyaangarden@gmail.com |
| Phone | (empty, add if you want a phone shown) |
| Address | Ghaziabad, Uttar Pradesh, India (city only, never the street) |
| Store type | Shopping-Store |
| Logo | `01_Brand/Logos/PNG_Transparent/gyaan-garden-logo-horizontal-transparent.png` (Dashboard → Add business Logo; **still to upload**) |

## 2. Social links (Store → Social Media Links)
Instagram `gyaangarden` · Pinterest `gyaangarden` · Facebook: add the page URL once it exists.

## 3. Policies (Settings → Policies)
| Policy | What is set |
|---|---|
| Cancellation & Refund | Our text from `04_Business/Legal_and_Terms/03_Refund_Policy.txt`, above Instamojo's required standard text |
| Shipping & Delivery | Digital delivery text, see `Page_Texts.md` §4 (replaces Instamojo's shipping text) |
| Privacy | Instamojo standard text (our own version: `04_Business/Legal_and_Terms/04_Privacy_Policy.txt`) |
| Terms & Conditions | Instamojo standard text (our own version: `04_Business/Legal_and_Terms/01_Terms_of_Use_and_License.txt`) |

## 4. Page content (Store editor → Builder)
Home: Hero banner, About Us text, Latest Products, "Why Buy From Us?" (Image & Text).
About Us page and FAQs page: Rich Text sections.
All texts: `Page_Texts.md`.

## 5. Kids theme script (Store → Scripts)
One page script: **Page = Store wide (All), Section = Head**, content = `store_theme_script.html` (paste the whole file).

What it does:
- Brand fonts (Baloo 2 headings, Nunito text) and colours, cream background, rounded cards and chunky pill buttons
- Hero banner: sky + hill background with Garden Friends illustrations (replaces the dark demo photo)
- Logo in the header (from GitHub through jsDelivr)
- About card with bee and snail, mint "Why Buy" panel with the Complete Pack image
- Footer: wavy top edge, yellow headings; trust badges in yellow circles
- Renames the theme's "Shipping in India" badge to **"Instant Digital Download"**

It loads pictures from `https://cdn.jsdelivr.net/gh/pk9560248029-web/gyaan-garden@master/…`, so:
- **Keep the repo public** and do not rename or move these files:
  `01_Brand/Logos/SVG_Vector/gyaan-garden-logo-horizontal.svg`,
  `03_Products/Illustrations/colour/gg-{sun,cloud,butterfly,bee,flower,ankur,snail-with-shell}.svg`,
  `02_Marketing/Website/Pre-Writing_Lines/gg-prewriting-lines-listing-07-complete-showcase.webp`
- jsDelivr caches files for up to a week; a changed picture can take that long to show.
- **To undo the whole look:** delete the script in Store → Scripts.
- If you switch theme away from Cipher, the class names will differ and the script needs rework.

## 6. Domain
Not connected yet. See `04_Business/Website_and_Domain_Plan.md`.

## Known Instamojo quirks
- An empty **Canonical URL** on a product makes Instamojo write a broken one (`…myinstamojo.comproduct/…`). Always fill it in.
- The dashboard checklist ("Add Contact Info", "Describe Your Business") may stay unticked even when the store shows the details; it seems to need a phone number and the old About field.
- Changing the product URL handle breaks old links; share `imojo.in/<code>` links instead.

# Website and domain plan

## The problem (5 Dec 2026)
Every PDF, the terms page inside every PDF, the listing images, the email signature and the brand kit point to **www.gyaangarden.com** (and **/terms**).
That address is a **GoDaddy parking page** with ads and a "Get This Domain" button. Buyers who click it see no Gyaan Garden content.
The real store is **gyaangarden.myinstamojo.com**.

## Step 1: own the domain
- [ ] Log in to GoDaddy and check whether `gyaangarden.com` is in your account.
  - In your account → go to Step 2.
  - Not in your account → buy it now (GoDaddy, or Instamojo → Domains → Buy a Domain). Choose auto-renew.
- [ ] Optional: also buy `gyaangarden.in`.

## Step 2: point it at the store
Instamojo → Store → **Custom Domain** → "Already have a domain? Link it". Follow Instamojo's DNS instructions in GoDaddy (they give the exact records). Use `www.gyaangarden.com` as the main address.
- [ ] `https://www.gyaangarden.com` opens the store
- [ ] `https://gyaangarden.com` (without www) redirects to it
- [ ] HTTPS padlock shows

## Step 3: make /terms work
PDFs link to `www.gyaangarden.com/terms`. After linking:
- [ ] Check whether `/terms` opens Instamojo's Terms page. If not, create a custom page (Store editor → Pages → Create New Page) with the URL handle `terms` and paste `04_Business/Legal_and_Terms/01_Terms_of_Use_and_License.txt`.
- [ ] Click the links in one PDF to confirm.

## Step 4: update the setup records
- [ ] SEO canonical URLs on every product → the new domain.
- [ ] Instagram bio link → `https://www.gyaangarden.com`.
- [ ] `02_Marketing/Website/Instamojo_Store/README.md` → domain section.

## Until it is fixed
New PDFs and images keep using www.gyaangarden.com (brand rule), so the domain must be live before more buyers arrive. Do not change the PDFs to the myinstamojo address.

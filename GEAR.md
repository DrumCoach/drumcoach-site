# Gear guide: affiliate setup

The Gear guide page is `gear/index.html`. The products are in `_data/gear.yml`. The shops and your affiliate IDs are in `_config.yml` under `shops:`. Until you paste an ID, that shop's buttons are plain links with no "paid link" label and the paid-link notice stays hidden, so the page is safe to publish today.

## Which programs to join, in this order

| Shop | Where to apply | Pays (check when you join) | What it needs |
|---|---|---|---|
| Sweetwater (US) | Their in-house creator program. Ask through sweetwater.com, or find it on FlexOffers / impact.com | Reported up to 7% for creators; networks list lower rates | Aimed at creators and review sites. They've taken channels from about 5,000 followers, so the site alone may not get in at first. |
| Guitar Center (US) | impact.com (search "Guitar Center") | Listed around 5% | An impact.com account, your site URL, a short note on your audience. Low-traffic sites can be turned down. |
| Amazon Associates (US) | affiliate-program.amazon.com | 3% on musical instruments and headphones | Easy to join, but Amazon reviews you only after **3 sales from other people within 180 days**, or the account closes (you can reapply). Wants a site with real content. Each country (amazon.co.uk etc.) is a separate account. |
| Thomann (UK and Europe) | thomann.clickfire.de | 3.5% for websites, 4.5% for creators, 14-day cookie | **At least 500 visits a day** or 5,000 social followers. Turned off on the page until then (`show: false`). |

Roland doesn't run a public affiliate program; buy-links for Roland kits go through the shops above.

## Rules that matter

- **No affiliate links inside the app.** Amazon's agreement forbids its links in any client-side application except approved mobile apps, and Thomann forbids them in software. So the app only links to this web page, and the shop links live here.
- **Disclose clearly, before the links.** The FTC wants a clear disclosure near the links, not only in a footer. The page shows a notice at the top and "paid link" on each affiliate button. Amazon also requires the exact sentence "As an Amazon Associate I earn from qualifying purchases", which appears once your Amazon tag is set.
- **No prices from Amazon** except through its API with a timestamp, which the page does automatically once "Amazon photos and prices" below is set up and prices are switched on. Until then it shows rough budget bands, which is allowed.
- **No Amazon star ratings or reviews.** Amazon's rules ban showing them unless they come through its API, and its current API (the Creators API, which replaced PA-API in 2026) doesn't return them. The page shows its own badges instead (Bestseller, Reviewers' pick, Best value), each based on a cited source.
- **App Store.** Linking out to a web page about physical goods is fine (guideline 3.1.3(e): physical goods must not use in-app purchase). Keep the in-app link's wording honest, such as "Gear guide (opens website)".
- If you're in the UK, the ASA also expects affiliate content to be labelled as advertising. "Paid link" next to each link covers that.

## After you're accepted

1. Paste your ID into that shop's `id:` in `_config.yml`.
2. For Sweetwater, Guitar Center (Impact) and Thomann, copy the deep-link format from the shop's dashboard into `affiliate_url`. Put `{url}` where the shop's link goes and `{id}` where your ID goes. Amazon's format is already filled in.
3. To link one product directly instead of a search, add it under that item in `_data/gear.yml`:
   ```yaml
   links:
     amazon: "https://www.amazon.com/dp/XXXXXXXXXX?tag=yourtag-20"
   ```
   Paste the full affiliate link from the shop's own link tool (for Amazon, SiteStripe).

## Product photos

A card shows a photo only when its item has one; cards without a photo show no picture area. Add a photo with `image:` on an item in `_data/gear.yml`. Only use photos you're allowed to use:

- **Your own photos.** Best and safest. A photo of your own TD-17 would suit its card well. Put the file in `assets/gear/` and write `image: "assets/gear/td17.jpg"`.
- **Amazon images, once you're an Associate.** Amazon lets you show its product images only through its own tools (SiteStripe's Image link, or the Creators API once you have enough sales: see "Amazon photos and prices" above), and the image must link to Amazon with your tag. Never save Amazon's photos and upload them yourself.
- **Affiliate program product feeds.** Once accepted, Impact (Guitar Center) and Sweetwater offer product feeds or creatives with images you may use in your affiliate links. Use those URLs as `image:`.
- **Manufacturer press photos.** Roland, Alesis, Tama and others publish press images for reviews and dealers. Their terms vary, so email the brand's press or marketing contact and ask to use them on an affiliate gear guide before you use any.
- **Never** copy photos from shops, review sites or Google Images. They belong to someone else, and sharing them can get your affiliate account closed or a takedown notice.

## Amazon photos and prices (switched off for now)

Once Amazon gives you API access, the page can show Amazon's own product photo, a direct product link and (if you want) the current Amazon price on each card. It's all built and switched off. Nothing changes on the site until you do the steps below.

**When:** Amazon gives Creators API access after **10 qualifying sales in 30 days** (Associates Central shows it under Tools > Creators API).

**How it works:** a GitHub Action (`_tools/gear-amazon.yml`, which you move into place in step 1) runs twice a day. It runs `_tools/amazon_fetch.py`, which asks Amazon about every card that has an `asin:`, writes `_data/amazon.json`, then builds and publishes the site. Your keys stay in GitHub's secret store, never in the code or on the page. This follows Amazon's rules: photos are never saved (only Amazon's image links, refreshed every run, well inside the 24-hour limit), prices show the time they were checked plus Amazon's required notice, and photos link to the product on Amazon. If a run fails, the page simply goes back to plain links, never old prices.

**Steps:**

1. Put the Action in place. GitHub only runs Actions from the `.github/workflows` folder (Claude can't write there on your Mac). In Terminal:
   `cd ~/Desktop/drumcoach-site && mkdir -p .github/workflows && git mv _tools/gear-amazon.yml .github/workflows/`
   then commit and push in GitHub Desktop. It does nothing until step 4.
2. In Associates Central, open **Tools > Creators API**, create a credential and copy its **Credential ID** and **Credential Secret**.
3. Add ASINs. An ASIN is the 10-character code after `/dp/` in an Amazon product URL (SiteStripe shows it too). In `_data/gear.yml` add a line under each pick, for example `asin: "B0XXXXXXXX"`. Check it's the exact model and the version sold new by Amazon or a big seller. Tip: with the keys set in your Terminal, `python3 _tools/amazon_fetch.py --suggest` lists likely ASINs for every pick without one.
4. On GitHub, open the **drumcoach-site** repository > **Settings > Secrets and variables > Actions**:
   - **Secrets** tab: add `AMAZON_CREDENTIAL_ID`, `AMAZON_CREDENTIAL_SECRET`, and `AMAZON_PARTNER_TAG` (your tag, like `drumcoach-20`).
   - **Variables** tab: add `AMAZON_API` with the value `on`.
5. **Settings > Pages > Build and deployment > Source**: choose **GitHub Actions** (the Action now publishes the site).
6. **Actions** tab > **Website with Amazon data** > **Run workflow**. When it's green, open the Gear guide and check a few cards.
7. Prices are off by default. To show them, set `prices: true` under `amazon_api:` in `_config.yml`. Photos are on (`photos: true`).

**To switch it all off:** set the `AMAZON_API` variable to `off` and set Pages' Source back to **Deploy from a branch** (main, / root).

**Good to know:**
- A photo you add yourself with `image:` always wins over Amazon's.
- GitHub pauses scheduled Actions after 60 days with no activity in a repository. The Action re-enables itself each run to stop that, but if GitHub ever emails you that it paused it, open the Actions tab and press **Enable workflow**.
- If your credential is for Europe or Japan instead of the US store, add an Actions variable `AMAZON_TOKEN_URL` (EU: `https://api.amazon.co.uk/auth/o2/token`, Japan: `https://api.amazon.co.jp/auth/o2/token`).
- Losing API access (for example, fewer than 10 sales in 30 days) just makes runs fall back to plain links.

## Sort buttons

The page has sort buttons (Recommended, Most popular, Best value, Lowest price, Top end) that work without scripts. Each item in `_data/gear.yml` carries the data they use: `price` (its rough price rank in its section, 1 = cheapest), `popular` (2 = on bestseller lists, 1 = reviewers' top pick) and `value: true` (reviewers call it the best value or best budget pick, which also shows a "Best value" label). "Recommended" is simply the order of the file. When you add an item, give it a `price` rank and shift the others.

## Keeping the list honest

The picks come from MusicRadar, Drumspy and Melodics buying guides updated between August and December 2026, checked against bestseller data (Amazon sales estimates from ASINsight, July 2026, and Reverb's 90-day best sellers). Items marked "bestseller" are the ones that show up high on those lists. Kits change every year, so check the list every few months. Never add a product because a shop pays more for it.

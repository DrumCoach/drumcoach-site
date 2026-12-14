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
- **No prices from Amazon.** Amazon only allows prices pulled live from its API, with a timestamp. The page shows rough budget bands instead, which is allowed.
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

Every card has a picture spot. Until you add a photo it shows a drawn icon for its section (our own artwork, so it's safe to use). Add a photo with `image:` on an item in `_data/gear.yml`. Only use photos you're allowed to use:

- **Your own photos.** Best and safest. A photo of your own TD-17 would suit its card well. Put the file in `assets/gear/` and write `image: "assets/gear/td17.jpg"`.
- **Amazon images, once you're an Associate.** Amazon lets you show its product images only through its own tools (SiteStripe's Image link, or the Creators/PA API once you have enough sales), and the image must link to Amazon with your tag. Never save Amazon's photos and upload them yourself.
- **Manufacturer press photos.** Roland, Alesis, Tama and others publish press images for reviews and dealers. Their terms vary, so email the brand's press or marketing contact and ask to use them on an affiliate gear guide before you use any.
- **Never** copy photos from shops, review sites or Google Images. They belong to someone else, and sharing them can get your affiliate account closed or a takedown notice.

## Sort buttons

The page has sort buttons (Recommended, Most popular, Best value, Lowest price, Top end) that work without scripts. Each item in `_data/gear.yml` carries the data they use: `price` (its rough price rank in its section, 1 = cheapest), `popular` (2 = on bestseller lists, 1 = reviewers' top pick) and `value: true` (reviewers call it the best value or best budget pick, which also shows a "Best value" label). "Recommended" is simply the order of the file. When you add an item, give it a `price` rank and shift the others.

## Keeping the list honest

The picks come from MusicRadar, Drumspy and Melodics buying guides updated between August and December 2026, checked against bestseller data (Amazon sales estimates from ASINsight, July 2026, and Reverb's 90-day best sellers). Items marked "bestseller" are the ones that show up high on those lists. Kits change every year, so check the list every few months. Never add a product because a shop pays more for it.

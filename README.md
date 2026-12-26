# Drum Coach website

A small website with five pages: the home page, the privacy policy (`/privacy/`), support (`/support/`, with Copyright and takedown), For artists (`/artists/`) and the Gear guide (`/gear/`). How to set up the Gear guide's affiliate links is in `GEAR.md`. It is ready for GitHub Pages, which builds it for free. It uses no cookies, analytics, web fonts or scripts, so nothing loads from other companies. (The Gear guide links to shops, but nothing is sent until someone clicks.)

## Change the name, email and other details

Open `_config.yml`. Every detail that might change is at the top: the app name, seller, support email, country, policy date, App Store link and minimum macOS. Change a value there and every page updates. Values still in `[SQUARE BRACKETS]` are placeholders you still need to fill in.

To rename the app, change `app_name` only. The page text, titles and footer all follow it. (The app icon in `assets/` is a picture, so swap those files too if the icon changes.)

## Publish on GitHub Pages

GitHub Pages on a free account only publishes public repositories, so put the site in a new public repository of its own and keep the app's code private.

1. On github.com, click **New repository**. Name it, for example, `drumcoach-site`. Choose **Public**. Click **Create repository**.
2. On the new repository's page, click **uploading an existing file**. Drag in everything inside this `website` folder (the files and the `_data`, `_layouts`, `_includes`, `artists`, `assets`, `gear`, `privacy` and `support` folders), not the `website` folder itself. Click **Commit changes**.
3. Go to **Settings**, then **Pages**. Under **Build and deployment**, set Source to **Deploy from a branch**, Branch to **main** and folder to **/ (root)**. Click **Save**.
4. After a minute or two the page shows your site's address, for example `https://andrewcook0.github.io/drumcoach-site/`. Open it and check the three pages.

Then use these addresses in App Store Connect and in the app's `StoreLinks`:

- Privacy policy URL: `<your site address>/privacy/`
- Support URL: `<your site address>/support/`

### Optional: your own domain

If you buy a domain such as `drumcoachapp.com`, go to **Settings**, **Pages**, **Custom domain**, type it in and follow GitHub's steps for the DNS records. Tick **Enforce HTTPS** once it's offered. Your addresses then become `https://drumcoachapp.com/privacy/` and so on. The "page not found" page only links correctly on a custom domain or a `username.github.io` repository; on a project address like the one above the other pages are unaffected.

## The list of removed songs

`removed-songs.json` is read by every open copy of the app: a song on it disappears from the app within about half an hour, without an update. Never move, rename or delete the file. It holds codes, not names, and no page links to it, but anyone with the address can open it.

Change it only with `Tools/removed-songs.py` in the app's repository; the steps are in the app's `Feedback/README.md`. This repository is public, so don't name the song, the artist or the reason in the commit message.

## Make a change later

Edit a file on github.com (click it, then the pencil icon) and commit. The site rebuilds by itself within a minute or two.

## Before launch

- Fill in `support_email`, `country` and `effective_date` in `_config.yml`.
- Add `app_store_url` once the app is live, so the button links to it.
- The privacy policy matches what the app did on 22 Dec 2026. If the app starts sending anything new, update `privacy/index.html`.
- This is not legal advice. If you sell in the EU or UK, a short check by a lawyer is cheap insurance.

## Preview on your Mac (optional)

The pages use Jekyll, which GitHub runs for you, so you don't need to install anything. To preview locally anyway: `gem install jekyll`, then `jekyll serve` in this folder, and open http://localhost:4000.

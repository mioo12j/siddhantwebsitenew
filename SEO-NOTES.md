# SEO Log & Roadmap — siddhantkumar.in

_Last updated: 2026-12-24_

This file documents the SEO work done across the site and the steps left to climb on Google.

---

## ✅ What's already in place (good foundation)

| Page | Title | Meta description | Canonical | Open Graph | Twitter | JSON-LD structured data |
|------|-------|------------------|-----------|------------|---------|--------------------------|
| Home (`/index.html`) | ✅ | ✅ | ✅ | ✅ (fixed) | ✅ (fixed) | ✅ Person, WebSite, WebPage, Book ×3, FAQPage |
| Guardians book (`book 1/`) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ WebSite, Person, Book+Offer, FAQPage |
| Book 2 teaser (`book 2/`) | ✅ | ✅ | ⚠️ update on deploy | ✅ | ✅ | ✅ Book, BreadcrumbList |
| Journal (`journal/`) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ Blog, BreadcrumbList |
| 404 (`404.html`) | ✅ | `noindex,follow` | — | — | — | — |

---

## 🔧 Changes made this round

1. **Fixed broken share image** — Home page `og:image`/`twitter:image` pointed to `og-image.jpg` (missing → blank link previews). Now points to the real `assets/book-cover.jpg`, with `og:image:alt`.
2. **New pages, fully optimised** — Book 2 teaser and Journal each ship with complete title/description/canonical/OG/Twitter tags + JSON-LD (`Book`, `Blog`, `BreadcrumbList`).
3. **Internal linking** — Home now links to Journal (nav + footer) and the Book 2 teaser. Journal and Book 2 link back to Home and the Guardians book. (Internal links spread "link equity" and help crawling.)
4. **Sitemaps**
   - `/sitemap.xml` — added the Journal; Book 2 entry templated (uncomment once its URL is final).
   - `book 1/sitemap.xml` + `book 1/robots.txt` — **new**, for the `guardians.` subdomain (previously had none).
5. **Crawlability & UX signals** — lazy-loaded heavy images, reading-progress + back-to-top, skip-to-content link, visible keyboard focus, `prefers-reduced-motion` support. These improve Core Web Vitals & accessibility, both ranking factors.
6. **Semantic HTML** — headings, `aria-label`s, descriptive image `alt` text already in good shape; review ARIA labels on the book page were corrected.

---

## ⚠️ Action items (need your input / hosting)

1. **Make a proper 1200×630 share image** (`og-image.jpg`) and update the `og:image` URLs. A book cover works but a wide banner (cover + name + tagline) previews better. Tools: Canva → 1200×630.
2. **Decide the Book 2 URL** (e.g. `gunfire.siddhantkumar.in` or `siddhantkumar.in/in-the-absence-of-gunfire/`), then:
   - update the `canonical`/`og:url` in `book 2/index.html`,
   - update the link in the Home "Explore the Book" button,
   - uncomment the Book 2 entry in `/sitemap.xml`.
3. **Compress images** — `assets/letter-5.jpg` is ~22 MB (huge). Target < 500 KB. Faster pages rank better. (A background task was already flagged for this.)
4. **Replace social `href="#"` placeholders** in the Home contact section with your real Instagram / LinkedIn / X URLs. (Social profiles + consistent name = entity/brand signals.)
5. **Real mailing list** — Book 2 waitlist & Journal newsletter currently post to FormSubmit (emails you). Swap the form `action` for Mailchimp/Buttondown/ConvertKit to actually build a list.
6. **Analytics** — add privacy-friendly analytics so you can see what's working. Either:
   - Plausible: `<script defer data-domain="siddhantkumar.in" src="https://plausible.io/js/script.js"></script>`
   - or Google Analytics 4 (needs a Measurement ID).

---

## 🚀 To actually climb on Google (off-page / ongoing)

1. **Google Search Console** — verify `siddhantkumar.in` AND `guardians.siddhantkumar.in` (separate properties), submit both sitemaps. Same for Bing Webmaster Tools.
2. **Google Knowledge Panel** — the `Person` + `Book` schema is the groundwork. Strengthen your entity by keeping name + role consistent everywhere and getting a Wikidata entry / author pages (Amazon Author Central, Goodreads).
3. **Backlinks** — the press coverage you already have is gold. Ask outlets/institutions that featured the book to link to `siddhantkumar.in`. Each quality link lifts rankings.
4. **Fresh content** — publish real Journal posts on a cadence. New, indexable text targeting phrases like "patriotic poetry book India", "poems about soldiers" pulls in search traffic.
5. **Amazon / Goodreads** — claim author profiles and link back; these rank highly for your book name and feed buyer intent.
6. **Target long-tail keywords** in Journal posts (e.g. "poem about a soldier's farewell letter", "Kargil Operation Vijay poem") — lower competition, high relevance.

---

## 🆕 The rebuild, 2026-12-24

**What changed for search**

1. **Every old address still works.** Nothing indexed was moved or removed. `/contact/` is new. The sitemap lists 221 pages with honest dates.
2. **Titles and descriptions** on the pages that were rebuilt fit what Google shows (about 60 and 155 letters) and each one is different.
3. **Structured data**: Person, WebSite, ProfilePage, Book, FAQPage, BreadcrumbList, Organization and ContactPage, and now also RescueWeaver as a TechArticle and a CreativeWork. The invented star ratings are gone: Google can penalise a site for ratings nobody gave. The reviews that remain are the real letters.
4. **Share pictures**: every rebuilt page has its own 1200×630 picture.
5. **Speed**: no script, font or picture comes from another company's server. The homepage starts with about 2 MB on a phone, and the frames of the pop-up books are fetched only as the reader comes near them. Nothing jumps while loading.
6. **All the words are in the HTML.** Google reads the poems, the letters and the chapter list without running any script, and so does a reader with scripts switched off.
7. **For AI search**: `llms.txt` has the facts in plain text.
8. **Accessibility**: every rebuilt page passes the axe checker, works from the keyboard, and has a quiet version for people who turn animations off.

**Still open**

1. **Official social profiles.** The `Person` data links only to pages that could be confirmed. Add the real Instagram, X and LinkedIn addresses to `sameAs` in `_source/pages/ld.json`; it helps Google see that all of them are the same person.
2. **Search Console and Bing**: submit `https://siddhantkumar.in/sitemap.xml` again after this goes live, and ask for the homepage and the four book pages to be crawled again.
3. **Journal**: `gorkha-regiments.html` has no description, and those of `field-marshal-sam-manekshaw.html`, `captain-vikram-batra.html` and `para-sf-surgical-strikes.html` are very short. 234 journal pictures have no width and height, so the text moves a little while they load.
4. **Build guides**: the 125 guides have no share picture, and the titles and descriptions of many are longer than Google shows.

**How it is published (good to know before changing anything)**

1. **siddhantkumar.in** is served by Netlify from the branch `claude/siddhant-kumar-identity-site-ihc5h5` of this repository. A push to `main` alone does not change the live site. Keep the two the same, or point Netlify at `main` (Site configuration, Build & deploy, Branches).
2. **guardians.siddhantkumar.in** is a second Netlify site that follows the branch `guardians-book-site`. That branch holds only the Guardians page and its pictures.
3. **Leave "Pretty URLs" switched on in Netlify.** With it, `/journal`, `/projects` and `/contact` move on to the address with a slash at the end. Without it their pictures and links break.
4. **`_redirects`** sends every address the site ever had to the page that replaced it, so no link from Google or from another site ends on an error page. Add a line there whenever a page moves. The same file hides the working files (`_source`, `_build`, this note) from visitors and from Google, so page templates never compete with the real pages.
5. **`_headers`** lets a returning visitor keep pictures for a day and fonts for a month. So a picture that is swapped for a different one needs a new file name; pages, styles and scripts are always fresh.
6. Every build of the GitHub Pages workflow in `.github/workflows/` fails, because Pages is not switched on for this repository. It does no harm and can be deleted.

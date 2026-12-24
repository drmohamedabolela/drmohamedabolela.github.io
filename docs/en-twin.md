# English twin of a new article

Every Arabic article gets an English twin at `/en/articles/<N>/`. This is the whole procedure for a new article `<N>`.

## 1. Take the newest Arabic source

Arabic articles get corrected after publication (medical wording, red-flag lines), so never build from an old copy:

```
cd /workspace/site
git fetch origin main && git checkout origin/main -- .
```

Then compare `articles/<N>/index.html` with the live page `https://drmohamedabolela.github.io/articles/<N>/`. If the live page is newer than `origin/main`, use the live page. Translate from that file only.

## 2. Create the English page

Create `en/articles/<N>/index.html`:

- Copy the previous twin `en/articles/<N-1>/index.html` as the shell. It already has the English nav, footer, contact block, author box, WhatsApp button and `en.css`.
- Replace in the `<head>`: `<title>`, `meta description`, `og:title` / `og:description` / `og:url` / `og:image`, `twitter:*`, the `Article` JSON-LD (headline, url, description, wordCount, about, keywords, image, citation) and the `BreadcrumbList` (names Home / Articles / title, urls under `/en/`).
- Replace the whole `<article>` block with the translated article: the `All articles` link, the category `<small>`, `<h1>`, figure plus an English image `alt`, the lead paragraph, one `<section><h2>` per Arabic section, the `Key points` list, the `Sources` list with the same source URLs, the closing clinic line, the author figure, the warning box, the booking button and the `Next article` link.
- Point the language switcher at the Arabic page: `<a class="mb-lang" href="/articles/<N>/">العربية</a>`.
- Map every `href` to its English counterpart: `/en/...` for site pages, `/en/articles/<k>/` for related articles, `/assets/...` unchanged. No root-level Arabic link may remain except the switcher.

Rules for the words: the same facts, numbers, study names and source links as the Arabic; English written for English search intent, not a literal translation; names "Dr. Mohamed Abolela" and "Carving Clinics"; every title ends with ` | Dr. Mohamed Abolela`.

## 3. hreflang, both directions

Exactly three tags, in the `<head>` of both pages:

```html
<link rel="alternate" hreflang="ar" href="https://drmohamedabolela.github.io/articles/<N>/">
<link rel="alternate" hreflang="en" href="https://drmohamedabolela.github.io/en/articles/<N>/">
<link rel="alternate" hreflang="x-default" href="https://drmohamedabolela.github.io/articles/<N>/">
```

The English page also needs `<link rel="canonical" href="https://drmohamedabolela.github.io/en/articles/<N>/">`.

On the Arabic page add the same three tags plus the switcher `<a class="mb-lang" href="/en/articles/<N>/">English</a>`. Nothing else in the Arabic page changes: no rewording, no restructuring, no renamed headings. A page copied from another Arabic article inherits that article's hreflang and switcher, so check both and correct them.

## 4. sitemap.xml

Two entries, each with the same three alternates:

- `https://drmohamedabolela.github.io/articles/<N>/` with `lastmod` set to the publication date
- `https://drmohamedabolela.github.io/en/articles/<N>/` with the same `lastmod`

Start from the current file (`git show origin/main:sitemap.xml`) so nothing is duplicated.

## 5. English articles index

`en/articles/index.html`: add a card at the end of the list, in the same shape as the others:

```html
<a href="/en/articles/<N>/" class="mb-art"><img loading="lazy" decoding="async" class="mb-thumb" src="/assets/img/<image>" alt="<English alt>"/><h3><English title without the brand suffix></h3><p><one line on what the article answers></p></a>
```

## 6. Files touched

1. `en/articles/<N>/index.html` (new)
2. `articles/<N>/index.html` (hreflang and switcher only)
3. `sitemap.xml`
4. `en/articles/index.html`

## 7. Publish and check

Publish with a content bundle: commit `bundle.tar.gz` to the repo root, the "Apply content bundle" action unpacks it and commits the files. Then check the live site:

- `/en/articles/<N>/` returns 200 and `/articles/<N>/` still returns 200
- exactly three hreflang tags on both pages, pointing at each other
- no Arabic link on the English page except the switcher
- the page appears once in the sitemap, in both languages
- a visual check of the English page against the Arabic one: nav, hero image, sections, sources, footer

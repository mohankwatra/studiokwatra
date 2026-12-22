# Studio Kwatra — website

The whole site is one file, `index.html`. Its styles, scripts and logo drawings are all inside it. It loads nothing from outside: the Inter font is in `fonts/` (licence in `fonts/OFL.txt`). The only outside call is the enquiry form sending to Web3Forms.

## Pages

The site is one page that switches views by the address after `#`:

| View | Address |
|---|---|
| Home | `index.html` or `#home` |
| Work | `#work` |
| A project | `#dunk-lab`, `#pilates-studio`, `#cafe`, `#store-or-salon`, `#bar` |
| Purpose (and its sections) | `#purpose`, `#purpose-approach`, `#purpose-give`, `#purpose-values`, `#purpose-sustainability`, `#purpose-delhi` |
| Careers | `#careers` |
| Enquiry | `#contact` |

## Changing text, photos and projects

The "Edit site" button only appears on the Claude version of the site. On GitHub, you change things by editing `index.html` (the pencil icon on the file page) and committing.


Near the bottom of `index.html` there is one line that starts with:

```html
<script type="application/json" id="sk-content">
```

Everything you can change lives in that line:

- `"text"`: replacements for any text on the site. A key such as `"hero.b"` replaces the hero tagline.
- `"img"`: photos for each frame.
- `"contact"`: address, phone, email and Instagram. The address and Instagram are empty for now, so the site hides them; fill them in edit mode and they come back.
- `"mq"`: the moving "front door" words.
- `"projects"`: the project list, in the order it shows on Work. Each has a title (`"t"`), a category and a type (`"cat"` and `"type"`, shown as "Fast casual / Loaded fries bar"), a location and a year. `"mood"` (`dawn`, `day`, `dusk` or `night`) tints the light on a concept that is still in the studio. `"st"` is the private status; it never shows on the site.

A project with no cover photo stays off the live site; it only appears while editing. Give it a cover (`p:<id>:cover`) and it becomes a full project with its own page.

### Adding photos on GitHub

1. Put the photo in the `images` folder, for example `images/hero.jpg`. Keep each photo under about 500 KB: 2400 px on the long side and JPG quality around 80 is plenty.
2. In the `sk-content` line, add it to `"img"`:

```json
"img":{"hero:bleed":"images/hero.jpg","p:pilates-studio:cover":"images/pilates-studio/01-cover.webp"}
```

3. Run `python3 tools/make-sizes.py` from the top of the repo (it needs Pillow: `pip install pillow`). It makes the smaller copies in `images/sizes/` and tells every page about them. Skip it and the photo still works, it just loads at full size.

**Why the copies.** While a photo loads, a blurred 20-pixel preview of it (written into the page by the same command) holds its place, and the photo fades in over it. Each photo slot downloads the smallest copy that is still sharp at its size on that screen: 600, 1200 or 1800 px wide, or a well-compressed full-size copy. Your originals stay as they are, as the master files. Only the first photo on a page loads straight away; the rest load as they come near the screen. A first visit to the home page is about 0.5 MB before the visitor scrolls, against 14.5 MB before.

Photo slot names:

| Slot | Where it shows |
|---|---|
| `hero:bleed` | The full-screen photo on the first screen, on a laptop or larger: landscape and dark, since the name and the tagline sit on it in white. Now The Fifth Bay bar |
| `hero:bleedm` | The same on a phone: an upright, dark photo. Now The Fifth Bay under the vaults |
| `hero:main`, `hero:day` | The old framed night and day photos. The full-screen hero doesn't show them; they stay in case it goes back |
| `p:<id>:cover` | Each project's cover on Home and Work, for example `p:dunk-lab:cover` |
| `p:<id>:hero` | The big photo at the top of a project page |
| `p:<id>:g0`, `p:<id>:g1` … | Gallery photos on a project page, in order. Use as many as you like: the page shows every one and keeps each photo's own shape, so nothing is cropped. Captions go in `text` as `p:<id>:cap0`, `p:<id>:cap1` … |
| `p:<id>:glay` (in `text`) | Optional editorial layout for that gallery, a list of rows read in order, e.g. `duo-l,side-r,duo-r,side-l`. `duo-l`: a large photo with a narrow one beside it. `duo-r`: a tall photo with a landscape offset beside it. `side-r` / `side-l`: one large photo with its caption beside it, right or left. `mid`: one photo, centred. `full`: one photo, full width. Photos left over after the list each get a `mid` row. Leave it out for the standard rhythm. Soft Pour uses it. |
| `p:<id>:dw0`, `dw1`… (in `img`) and `dwl0`, `dwn0`, `dwtall`, `dwwide` (in `text`) | The drawings. `dwl` is the label, `dwn` the sheet number (e.g. `E-01`; without it the site numbers them A-01, A-02…). `dwtall` lists the portrait sheets and `dwwide` the ones shown full width, e.g. `2,3`. Without `dwwide` the site makes every third sheet full width. The Fifth Bay uses all of them. |
| `p:<id>:brand` (in `text`) | The project's brand pieces (packaging, uniform, print, merch), by file name without the folder or `.webp`, separated by commas, e.g. `08-bag,06-uniform`. On the home page's photo wall these open the project at its Identity section; every other photo opens the project from the top. |
| `room:0`, `room:1` … | The line of rooms on Home, after the statement (captions: `room:cap0` …) |
| `wall:0`, `wall:1` … | The two sliding rows under "Start a project" on Home (even numbers top row, odd numbers bottom row) |
| `p:<id>:b0`, `p:<id>:b1` | Case study, Identity sheet: key artwork and the brand in use |
| `p:<id>:ap0` … | Identity sheet applications (labels: `p:<id>:apl0` …) |
| `p:<id>:pr0` … | Process: sketch, moodboard, render, site, opening day (labels `p:<id>:prl0` …, notes `p:<id>:prc0` …). The Process section and its link appear once the first photo is added |
| `p:<id>:pa0` + `p:<id>:pb0` … | From the sheet to the room: a brand piece and the room it lives in (line: `p:<id>:pc0` …) |
| `pur:main`, `pur:mid`, `pur:delhi` | The Purpose photos |
| `car:team` | The team photo on Careers |

**The corner logo.** The site puts the Studio Kwatra corner logo (vertical STUDIO, the orb, KWATRA) on the bottom-left of every photo slot, at about 7% of the frame's width (a little larger on the home render and the rooms strip), so no crop or screen size can cut it. It's white, and turns ink on photos with a bright corner. Drawings keep their own title blocks instead. So always upload photos **without** the logo baked in.

Photo slots without a picture stay hidden on the live site. Brand colours (`"sw"`, as `[["Red","#D01E18"], …]`) and the voice and notes text (`p:<id>:voice`, `p:<id>:note`) fill the rest of the Identity sheet.

## Going live on GitHub Pages

Settings > Pages > Build and deployment: choose "Deploy from a branch", then `main` and `/ (root)`, and save. The site appears at `https://mohankwatra.github.io/studiokwatra/` within a minute or two.

For your own domain, enter it under Settings > Pages > Custom domain, then at your domain registrar add four A records pointing to `185.199.108.153`, `185.199.109.153`, `185.199.110.153` and `185.199.111.153`, plus a `www` CNAME pointing to `mohankwatra.github.io`.

## Before launch

- The careers roles are samples; the note under them says so until they're replaced.
- The enquiry form sends through Web3Forms (web3forms.com): one email to hello@studiokwatra.com and a copy to Mohan's Gmail. The two access keys are near the bottom of `index.html` (search for `FORM_KEYS`; paste keys exactly as Web3Forms emails them, dashes included). The free plan covers 250 submissions a month. If nothing answers within 9 seconds, the visitor gets a WhatsApp link and an email link with their details already filled in, so no enquiry is lost.
- Use your own renders and photos, not stock images.

## Addresses and search

Every page has its own address: `/`, `/work/`, `/purpose/`, `/careers/`, `/contact/`, and one per finished project (`/soft-pour/`, `/fifth-bay/`, `/dunk-lab/`, `/overhead/`). A new project needs its own folder: copy one project's `index.html` into a folder named after the project's id and change the title, description, canonical and share lines at the top. Then add the same title to `PT` in `setHead` (in the script), so the tab keeps it when a visitor arrives from another page. The Practice page keeps the address `/purpose/`. Each address is its own copy of the page with its own title, description and share image, so search engines can list them separately. Old `#careers` style links still work and move to the new address.

- `sitemap.xml` and `robots.txt` tell search engines what to read.
- `og.jpg` is the picture shown when the site is shared on WhatsApp, LinkedIn and the like.
- `favicon.ico`, `favicon.svg`, `favicon-96.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png` and `site.webmanifest` are the browser and home-screen icons.
- `404.html` catches any other address and shows the right page if it can.

These files are generated together. If you change `index.html` by hand, change the copies in the page folders the same way.

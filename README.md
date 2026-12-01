# Studio Kwatra — website

The whole site is one file, `index.html`. Its styles, scripts and logo drawings are all inside it. The only thing it loads from outside is the Inter font from Google Fonts.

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
- `"contact"`: address, phone, email and Instagram.
- `"mq"`: the moving "front door" words.
- `"projects"`: the project list, in the order it shows on Work. Each has a title (`"t"`), a category and a type (`"cat"` and `"type"`, shown as "QSR / Loaded fries bar"), a location and a year. `"mood"` (`dawn`, `day`, `dusk` or `night`) tints the light on a concept that is still in the studio. `"st"` is the private status; it never shows on the site.

A project with no cover photo shows as "In the studio now": a placeholder tile on Work, and a name in the list beside the selected work on Home, with no link. Give it a cover (`p:<id>:cover`) and it becomes a full project with its own page.

### Adding photos on GitHub

1. Put the photo in the `images` folder, for example `images/hero.jpg`. Keep each photo under about 500 KB: 2400 px on the long side and JPG quality around 80 is plenty.
2. In the `sk-content` line, add it to `"img"`:

```json
"img":{"hero:main":"images/hero.jpg","p:pilates-studio:cover":"images/pilates-studio/01-cover.webp"}
```

Photo slot names:

| Slot | Where it shows |
|---|---|
| `hero:main` | The framed photo on the first screen (black and white until you point at it) |
| `p:<id>:cover` | Each project's cover on Home and Work, for example `p:dunk-lab:cover` |
| `p:<id>:hero` | The big photo at the top of a project page |
| `p:<id>:g0`, `p:<id>:g1` … | Gallery photos on a project page, in order. Use as many as you like: the page shows every one and keeps each photo's own shape, so nothing is cropped. Captions go in `text` as `p:<id>:cap0`, `p:<id>:cap1` … |
| `pur:main`, `pur:delhi` | The two photos on the Purpose page |

## Going live on GitHub Pages

Settings > Pages > Build and deployment: choose "Deploy from a branch", then `main` and `/ (root)`, and save. The site appears at `https://mohankwatra.github.io/studiokwatra/` within a minute or two.

For your own domain, enter it under Settings > Pages > Custom domain, then at your domain registrar add four A records pointing to `185.199.108.153`, `185.199.109.153`, `185.199.110.153` and `185.199.111.153`, plus a `www` CNAME pointing to `mohankwatra.github.io`.

## Before launch

- Replace the sample Instagram handle if it isn't yours (the phone number and hello@studiokwatra.com are real).
- The careers roles are samples; the note under them says so until they're replaced.
- The enquiry form sends through Web3Forms (web3forms.com): one email to hello@studiokwatra.com and a copy to Mohan's Gmail. The two access keys are near the bottom of `index.html` (search for `FORM_KEYS`; paste keys exactly as Web3Forms emails them, dashes included). The free plan covers 250 submissions a month. If nothing answers within 9 seconds, the visitor gets a WhatsApp link and an email link with their details already filled in, so no enquiry is lost.
- Use your own renders and photos, not stock images.

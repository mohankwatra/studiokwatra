# Studio Kwatra — website

The whole site is one file, `index.html`. Its styles, scripts and logo drawings are all inside it. The only thing it loads from outside is the Inter font from Google Fonts.

## Pages

The site is one page that switches views by the address after `#`:

| View | Address |
|---|---|
| Home | `index.html` or `#home` |
| Work (all, residences, brand & space) | `#work`, `#residences`, `#brand-space` |
| A project | `#p1` … `#p8` |
| Purpose (and its sections) | `#purpose`, `#purpose-approach`, `#purpose-values`, `#purpose-sustainability`, `#purpose-delhi` |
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
- `"projects"`: the project list. `"st"` is the private status; it never shows on the site.

### Adding photos on GitHub

1. Put the photo in the `images` folder, for example `images/hero.jpg`. Keep each photo under about 500 KB: 2400 px on the long side and JPG quality around 80 is plenty.
2. In the `sk-content` line, add it to `"img"`:

```json
"img":{"hero:main":"images/hero.jpg","home:res":"images/living-room.jpg","p:p1:cover":"images/residence-01.jpg"}
```

Photo slot names:

| Slot | Where it shows |
|---|---|
| `hero:main` | The framed photo on the first screen (shown in black and white) |
| `home:res`, `home:brand` | The two cards in "Two sides, one studio" |
| `p:p1:cover` … `p:p8:cover` | Each project's cover on Home and Work |
| `p:p1:hero` | The big photo at the top of a project page |
| `p:p1:g0`, `p:p1:g1`, `p:p1:g2` … | Gallery photos on a project page, in order. Use as many as you like: the page shows every one and keeps each photo's own shape, so nothing is cropped. Captions go in `text` as `p:p1:cap0`, `p:p1:cap1` … |
| `pur:main`, `pur:delhi` | The two photos on the Purpose page |

## Going live on GitHub Pages

Settings > Pages > Build and deployment: choose "Deploy from a branch", then `main` and `/ (root)`, and save. The site appears at `https://mohankwatra.github.io/studiokwatra/` within a minute or two.

For your own domain, enter it under Settings > Pages > Custom domain, then at your domain registrar add four A records pointing to `185.199.108.153`, `185.199.109.153`, `185.199.110.153` and `185.199.111.153`, plus a `www` CNAME pointing to `mohankwatra.github.io`.

## Before launch

- Replace the sample Instagram handle if it isn't yours (the phone number and hello@studiokwatra.com are real).
- The enquiry form sends through Web3Forms (web3forms.com): one email to hello@studiokwatra.com and a copy to Mohan's Gmail. The two access keys are near the bottom of `index.html` (search for `FORM_KEYS`; paste keys exactly as Web3Forms emails them, dashes included). The free plan covers 250 submissions a month. If nothing answers within 9 seconds, the visitor gets a WhatsApp link and an email link with their details already filled in, so no enquiry is lost.
- Use your own renders and photos, not stock images.

# dinoarla.com

Personal site of Dino Arla, built with Jekyll on the
[al-folio](https://github.com/alshedivat/al-folio) theme (MIT, see `LICENSE`).
Deployed to GitHub Pages by `.github/workflows/deploy.yml` on every push to `main`.

## Structure

| Path                                | Contents                                                                                  |
| ----------------------------------- | ----------------------------------------------------------------------------------------- |
| `_pages/`                           | Site pages. English `name.md`, Indonesian `name.id.md` (permalink `/id/name/`)            |
| `_includes/pages/`                  | Shared page bodies used by both the EN and ID versions                                    |
| `_posts/`                           | Blog notes                                                                                |
| `_projects/`                        | Project cards                                                                             |
| `_news/`                            | Activity timeline (`text` in English, `text_id` in Indonesian)                            |
| `_bibliography/papers.bib`          | Publications and innovations                                                              |
| `_data/`                            | YAML data: `i18n.yml` (UI strings), `books.yml`, `shelves.yml`, `venues.yml`, socials, CV |
| `_layouts/`, `_includes/`, `_sass/` | Templates and styles (custom styles live in `_sass/_custom.scss`)                         |
| `assets/`                           | Images, PDFs, JS (`assets/js/pub-fx.js`), Open Graph cards in `assets/img/og/`            |
| `island/`                           | Energy Atlas, the 3D portfolio at `/island/`                                              |
| `scripts/og/`                       | Open Graph card generator (`python3 scripts/og/build_og.py [card…]`)                      |

## Local build

```bash
bundle install
bundle exec jekyll serve
```

Ruby 3.3 is recommended. On macOS, set `SDKROOT=$(xcrun --show-sdk-path)` if native gems fail to compile.

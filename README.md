# Nirgudkar Healthcare website

Static website for **Nirgudkar Healthcare**, the eye clinic of Dr Isha Nirgudkar in Thane.

Pages: Home, About, Services, FAQ (12 questions, each with sources), Blog (5 referenced articles), Contact (appointment form that opens WhatsApp).

## Structure

- `src/content.py`: all text: clinic details, services, FAQ, blog posts
- `src/build.py`: generates the HTML into `docs/`
- `docs/`: the built site (served by GitHub Pages), plus `docs/assets/` for CSS, JS and icon

## Editing

1. Edit `src/content.py` (or `docs/assets/style.css` for design).
2. Run `python3 src/build.py`.
3. Commit and push.

## Before going live

- Replace the placeholders in `SITE` in `src/content.py`: phone, WhatsApp number, email, address, hours, map query.
- Add the doctor's verified qualifications and registration on the About page (`build.py`, marked `TODO`).
- Add a real photo in place of the "IN" monogram if wanted.
- Have the doctor review all FAQ and blog content.

## Publishing with GitHub Pages

Repository **Settings → Pages → Build and deployment → Deploy from a branch → `main` / `/docs`**.

## Content sources

FAQ and blog content is based on public guidance from the American Academy of Ophthalmology (aao.org), the US National Eye Institute (nei.nih.gov), the NHS (nhs.uk), the World Health Organization (who.int) and the CDC (cdc.gov). Each page links its sources.

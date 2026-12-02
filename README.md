# SALTON website

A one-page site for SALTON: the name, the fire picture, the EP 1 tracklist, the next show, a short About, and the real links.

## Looking at it

Open `SALTON Website (single file).html` in any browser. Everything is embedded in that one file.

`index.html` is the source. It loads pictures, fonts and audio from `assets/`. After editing it, run `python3 build.py` to rebuild the single file.

## What is real

- Instagram: https://www.instagram.com/salton.fm/ (@salton.fm)
- Email: saltonofthesea@gmail.com
- Track titles, left exactly as they were: Muscat, Rob the Bank, Let Me Go, Cadilac, All I Know.
- Twenty-second excerpts for Muscat, Rob the Bank, and All I Know.

## What still needs Brandon

| What | Where in `index.html` | Now |
|---|---|---|
| About | `<section id="about">` | A draft of three sentences, for him to replace with his own words. The page does not label it as a draft. |
| Streaming and the mailing list | `<nav class="links">` | Not on the page. Nothing is on streaming yet, and there is no mailing-list address. A comment there names Spotify, Apple Music, Bandcamp, SoundCloud, YouTube, and the mailing list. Add an `<a>` only when the URL is real. No brackets, no `href="#"`. |
| Show | `<section id="live">` | Feb 6, Dear Tomorrow, release party. No city, no door time, no ticket link. Do not invent them. When a real ticket URL exists, add `<a class="tix" href="THE_URL">Tickets</a>` inside the listing. |
| Tracks 3 and 4 | `<section id="record">` | Let Me Go and Cadilac say "Soon" until there are excerpts. |
| Domain | `<head>` | No public URL yet. The canonical link, `og:url`, and the share image are relative. When a domain is chosen, make them absolute. The image has to be a full URL for most previews, for example `https://example.com/assets/og.jpg`. GitHub Pages is not turned on. |

Do not mention Wine Dark Records on the public page.

Naming note, not changed on the page: Brandon has called a song "Cadillac (formerly All I Know)". The page still lists Cadilac and All I Know as two tracks, spelled as they were. Leave them until he decides.

## Feedback

Open an issue, or edit `index.html` and send a pull request. Notes on wording are as useful as edits.

## Files

- `assets/the-fire.svg`: the main graphic, traced to vector from the label print. The two players sway slowly, and on the site they move in time with whichever excerpt is playing. CSS only. The same drawing is pasted inline in `index.html` between the `FIRE` markers.
- `assets/og.jpg`: the share image. The fire graphic, full, on the site background, 1200 by 630.
- `assets/favicon.svg`: the S from the wordmark, on the haze background. `favicon-32.png` and `apple-touch-icon.png` are the same mark, for tabs and phones.
- `assets/*-study.mp3`: 20-second working excerpts of three EP songs.
- `index (v2, graphic version).html`: the earlier, louder layout, kept for reference. It is not the site.
- `assets/fonts/`: the three typefaces from the brand kit, with their licences.

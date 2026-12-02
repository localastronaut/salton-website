# SALTON website (mockup)

A one-page site for SALTON: the name, one moving picture, the EP 1 tracklist, the next show, a short About and links.

## Looking at it

Open `SALTON Website (single file).html` in any browser. Everything is embedded in that one file.

`index.html` is the source. It loads pictures, fonts and audio from `assets/`. After editing it, run `python3 build.py` to rebuild the single file.

## What still needs filling in

Everything in [square brackets] on the page is a placeholder. All of it is in `index.html`.

| What | Where in `index.html` | Now |
|---|---|---|
| About text | `<section id="about">` | A one-line draft by Claude. Needs Brandon's own words: what SALTON is, what it sounds like, what's coming. Two or three sentences. |
| Links | `<ul class="links">` | Marked "Coming soon" until the music is out: Spotify, Apple Music, Bandcamp, SoundCloud, YouTube, Instagram, Mailing list, as plain names. When one exists, turn its `<li>Name</li>` into `<li><a href="ADDRESS">Name</a></li>`. Delete any that won't exist, and remove the "Coming soon" tag from the heading once most are live. |
| Show | `<section id="live">` | Feb 6, Dear Tomorrow, Release party. Needs the city, door time and a ticket link. |
| Tracks 3 and 4 | `<section id="record">` | Let Me Go and Cadilac say "Soon" until there are excerpts. |

## Feedback

Open an issue, or edit `index.html` and send a pull request. Notes on wording are as useful as edits.

## Files

- `assets/the-fire.svg`: the main graphic, traced to vector from the label print. The two players sway slowly, and on the site they move in time with whichever excerpt is playing. CSS only. The same drawing is pasted inline in `index.html` between the `FIRE` markers.
- `assets/*-study.mp3`: 20-second working excerpts of three EP songs.
- `index (v2, graphic version).html`: the earlier, louder layout, kept for reference.
- `assets/fonts/`: the three typefaces from the brand kit, with their licences.

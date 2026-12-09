# ride.json schema

One JSON file describes a whole ride. `examples/araku.json` is a complete, working example: copy its shape.

| Key | Type | What it holds |
| --- | --- | --- |
| `title` | string | Page and tab title, 2 to 4 words, e.g. "Dhanushkodi Coast Ride" |
| `search` | string | 2 to 4 plain sentences describing the page (what it is, how it looks). No personal details |
| `app.name` | string | App name under the phone icon, short: "Araku Ride" |
| `app.slug` | string | Lowercase letters and digits only, starts with a letter: `dhanushkodi` |
| `app.appId` | string | `com.souravsahoo.ride.<slug>`. Keep `com.souravsahoo.arakuride` for Araku only |
| `app.file` | string | APK file stem, letters, digits, dash: `Dhanushkodi-Ride` |
| `colors` | object | Optional CSS overrides: `g` (main colour), `gd` (darker main, poster ground), `mari` (accent). Hills: green `#1f4a36`/`#143426`. Coast: sea `#14506a`/`#0f3d52`. Accent stays `#f2a234` unless the place suggests another |
| `hero.scene` | `"hills"` or `"coast"` | Poster picture: misty ghats, or sea, sand and palms |
| `hero.kicker` | string | Small line above the title: "4 days · 3 nights · from Vijayawada" |
| `hero.title` | string | Poster title, 3 to 6 words: "Into the clouds of Araku" |
| `hero.sub` | string | One sentence under the title |
| `figs` | 4 × [value, label] | Strip figures: total km, a signature feature, stays, temperature or similar |
| `route` | URL | Google Maps directions: `https://www.google.com/maps/dir/Start/Stop1/Stop2/Start` |
| `days[]` | array | One per riding day |
| `days[].n` | string | "1", "2", ... |
| `days[].route` | string | "Vijayawada → Lambasingi" |
| `days[].km`, `days[].hrs` | string | "~380 km", "8–9 hrs" |
| `days[].stay` | string | Tonight's stay, or "Home" on the last day |
| `days[].stops[]` | array | `{time, name, note, tags, q}`. `time` like "5:00 AM". `note` one short line, may be "". `q` = Google Maps search text |
| `stops[].tags` | array | From: Film, Roadside, Short walk, Steps, Ghat, Highway, Food, Stay, Rest, Home, Optional. "Film" turns the dot orange |
| `stays[]` | array | `{night, name, note, q}`. `night` like "Night 1 · Lambasingi"; `note` with price "from about ₹X a night" when known |
| `notes[]` | array | 3 or 4 cards: `{h, items:[...]}` or `{h, p:"..."}`. Gear for the weather, camera kit, walking notes, booking or permit notes |
| `kit[]` | array | Cameras: `{id, label, role, use, settings:[...]}`. Ids used by shots. Default kit is in SKILL.md |
| `shoot[]` | array | One per day: `{n, scenes:[...]}`; `n` must match a ride day |
| `scenes[]` | array | `{code, time, place, q, why, shots:[...]}`. `code` "D2-S1"; evening item "D2-EV" |
| `shots[]` | array | `{cam, what, how}`. `cam` is a kit id or "ALL". `what` = the shot, `how` = mount and settings |
| `footer` | string | Optional small print at the bottom |

Rules the build script checks: all keys present, slug/appId/file shapes, exactly 4 figs, shoot days match ride days, unique scene codes, every `cam` is a kit id or ALL.

Writing rules: no em dashes; short plain lines; times in 12-hour "6:30 AM"; ranges with an en dash "8–9 hrs".

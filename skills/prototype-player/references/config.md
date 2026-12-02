# Prototype player · config reference

Everything below lives in `cfg()` at the top of the player's script (`template/Main.dc.html`). The ENGINE below it is never edited.

## Fields

| Field | What it does | Example |
| --- | --- | --- |
| `features` | On/off per part (missing = on) | `{ events: false, gallery: false }` |
| `link` | The target canvas's link, used by Copy link | `https://claude.ai/artifact/<id>#play-Player` |
| `startImmersive` | Open in immersive mode | `true` |
| `startFrame` | Device frame on at the start (each viewer's choice is remembered after that) | `false` |
| `project`, `name` | Sidebar header: small project name over the flow name | `Checkout · Guest flow` |
| `prefix` | Storage and sync names, one per player on a canvas | `co` |
| `langKey`, `langs`, `startLang` | Language switch; reuse the key the boards already use | `site-lang` · `[['en','English','EN'],['sv','Svenska','SV']]` |
| `devices`, `startDevice` | Device sizes and the one it opens on | `mobile: [390, 844, 'Mobile']` |
| `bezels` | Optional device images per device (see Device frame) | `{}` |
| `theme` | Player colours (light look) | `accent: '#306c78'` |
| `defaults` | The flow's data; `screen` is required | `{ screen: 'cart', items: 2 }` |
| `steps` | The step dropdown, in order | `{ k: 'pay', n: '3', t: 'Pay', note: 'Last step' }` |
| `screens` | Each screen: step, title, board, switches, events, next actions, links | `{ k: 'paid', st: 'pay', t: 'Paid', board: 'Flow', nx: [...] }` |
| `presets` | Named one-click states; `star: true` marks the main path | `{ k: 'empty', t: 'Empty cart', d: { screen: 'cart', items: 0 }, device: 'mobile', lang: 'sv' }` |
| `controls` | Switches: a data key and its options | `items: { label: 'Items', key: 'items', opts: [[0,'0'],[1,'1'],[5,'5']] }` |
| `events` | Things outside the user's control; `fire(d, shared)` returns `{ go, patch, info }` | `+1 day` · `Deadline passes` |
| `rules` | Fix impossible states after every change | `if (d.screen === 'ended') d.days = 0;` |
| `onMove` | Update shared data when the screen changes; return a patch or `null` | `confirm → done` adds 1 to `chosen` |

**Screens:** `k` key · `st` step key · `t` title · `board` (file name without `.dc.html`, for "Open board") · `ctl` switch ids · `ev` event ids · `hide` (only reached through a next) · `size` `[w, h]` to override the device · `doc` / `figma` optional links (shown next to Open board, sent with Copy link).

**Next actions (`nx`):** `[label, screen, patch]`; the first is the main button, the next two are small links. `{ label, info }` for a step that has no screen yet. Can be a function `(d, shared) => [...]`.

## Feature switches

| Switch | Part |
| --- | --- |
| `devices` | Device icons |
| `language` | EN/SV switch for every board |
| `gallery` | Play / All screens tabs + gallery |
| `openBoard` | "Open board" link next to the screen title |
| `subScreens` | List of screens inside the current step |
| `next` | Main next button + 2 small links |
| `backRestart` | Back + Start over |
| `switches` | Per-screen switches (`controls`) |
| `events` | Events (`events`) |
| `rules` | Safety rules after every change |
| `shared` | `onMove` shared data across screens and boards |
| `remember` | Remembers tab, screen, switches and device after a reload |
| `sync` | Two-way sync with the flow board on its own |
| `clickThrough` | `data-go` and board links inside the stage move the player |
| `immersive` | Full-window mode with a floating panel |
| `deviceFrame` | Device frame switch: real bezels from `bezels`, else a drawn body |
| `screenshots` | Screenshot button (frame on), sends a snapshot to the Screenshots board |
| `share` | Copy link (canvas link + state code) and Paste code |
| `presets` | Named states from `presets`, with an out-of-date check |
| `shortcuts` | ← → back / next · L language · D device · ? the list (only while the player has focus) |
| `translationCheck` | Flags "[EN]" lines on the screen; copies a list across screens |

## Panel tabs

- The panel is split into tabs so it stays short: **Flow** (steps, next actions, switches, events) · **Presets** · **Share** · **Check** (translation check, with a count badge when lines are still untranslated).
- A tab only shows when its part is on; with only Flow on, there's no tab bar. ← → move between tabs when a tab has focus. The open tab is remembered.

## Share & presets

- The canvas does not pass state through a link, so **Copy link** copies the canvas `link`, a state code (`PP1:<prefix>:…`) and the screen's Doc and Figma links. The code holds the screen, the data that differs from `defaults`, the device and the language.
- **Paste code:** paste the code, or the whole copied message, then Open state. A code from another player, or for a screen that's gone, says so instead of failing quietly.
- **Presets:** named states in the panel; ★ marks the main path. A preset whose screen, data key or switch value no longer exists shows "Out of date" and doesn't move.
- If the canvas blocks the clipboard, the text opens in a box to copy by hand.

## Shortcuts

- ← Back · → main next action · L language · D device (Mobile → Tablet → Desktop; Auto first in immersive) · ? the list · Esc closes it.
- Keys work only while the player has focus, never while typing in a field.

## Translation check

- In any language but the first, lines still marked "[EN]" are outlined on the screen and listed in the panel.
- Copy list adds this screen (with its step) to a list and copies the whole list; more copies in the same session add to it, with a running count and Clear list.
- It finds the "[EN]" marker only.

## Screenshots

- With the device frame on, a **Screenshot** button makes a 2x PNG of the device (frame + screen) with html-to-image (bundled in `vendor/`, uploaded to the canvas as an asset).
- Images land on the **Screenshots** board (`template/Shots.dc.html`): Download PNG, Copy image, Open in player, Copy code, Remove. Up to 24 are kept, per browser (IndexedDB `pp-shots`).
- The Screenshots board has its own `conf()`: same `prefix` and `langKey` as the player.

## Device frame

- Mobile and tablet screens sit in a drawn device body: dark bezel, rounded corners, side buttons, a camera pill (phone) or dot (tablet). Desktop stays a plain window.
- Real bezels: upload device images to the canvas and add them to `bezels`: `{ name, src: '/_blob/<id>', w, h, x, y, screen: [w, h] }` (`w × h` = the whole image, `x, y` = where the screen sits, `screen` = the device size it fits). Only use images whose licence allows it.
- The whole device scales to fit the stage. Not shown for screens with their own `size`, or in immersive Auto.

## Immersive mode

- Expand icon next to the flow name: the screen fills the window; the panel floats over it.
- Floating panel top row: minimize (collapse to a round button with the step number) and exit first; on the right a View button (e.g. `SV · Auto`).
- View tray: Language and Device (Auto · Mobile · Tablet · Desktop), then Cancel / Save. Auto fills the window and follows its width (under 600 px mobile, under 1024 tablet, else desktop); a named device shows its frame scaled to fit.
- The round button can be dragged or moved with arrow keys (Shift = bigger steps). Mode, collapsed state, position and View setup are remembered.
- The flow gets `fit="true"` in Auto and must fill the window (`this.isFit()` → width 100%).

## Make screens clickable

- No code: `data-go="screenName"` on a button or link (optional `data-patch='{"key":1}'`).
- In code: `this.go({ screen: 'x' })` in the flow component.
- Links: a link to a screen's board works when only one screen uses that board.

## Watch out for

- One flow per player.
- Gallery thumbnails get `thumb="true"` and must not move the player.
- Two players with the same prefix on one canvas drive each other.
- Storage is per browser: "remembers your place", screenshots and presets you pick stay on that viewer's machine.

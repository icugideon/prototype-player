# Prototype player

A clickable flow player for Claude Design canvases. Point it at your screens and you get a control panel next to a live prototype: steps, switches for data and time, device frames, EN/SV, presets, share codes, screenshots and an immersive full-window mode.

Think of a TV and its remote: the player is the remote, your flow is the TV, and one config block is the channel list.

## Install

In Claude (Cowork or Claude Code):

```
/plugin marketplace add icugideon/prototype-player
/plugin install prototype-player@prototype-player
```

Or download the latest `.plugin` file from Releases and open it in the Claude desktop app.

## Use

Open a chat with your Design canvas and say:

> Add the prototype player to [canvas link] for the [name] flow.

Have this ready: the canvas link, the steps in order, the screens in each step (or point at the boards), and the switches and events that matter. Claude asks which player parts you want, builds the player on your canvas and publishes it.

| Skill | What it does | Say |
|---|---|---|
| prototype-player | Adds a clickable flow player to a design canvas | "make this flow playable" |

## What you get

- **Navigation:** step dropdown with progress dots · sub-screen list · main next + 2 small links · Back · Start over · keyboard shortcuts
- **Controls:** per-screen switches · events (time passes, deadline…) · safety rules · presets
- **View:** device switch · device frame + screenshots · EN/SV for every board + translation check · All screens gallery · immersive mode
- **Share & sync:** Copy link + state code · two-way sync · click-through · remembers your place · shared data across boards

Every part is a switch in `cfg().features`, so each project only gets what it needs. Full reference: `skills/prototype-player/references/config.md`.

## Works with

- **product-design-kit** — calls this plugin for its prototype step: https://github.com/icugideon/product-design-kit

## Credits

Screenshots use [html-to-image](https://github.com/bubkoo/html-to-image) (MIT), bundled in `skills/prototype-player/vendor/`.

## License

MIT

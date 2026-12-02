# Maintaining

The template canvas ("Prototype player · template") is the workshop. This repo is the shelf: what users install.

## Ship an update

1. Improve the player on the template canvas and test it there.
2. In a Claude chat, say: "Publish the prototype player". Claude:
   - reads `Main.dc.html`, `Flow.dc.html` and `Shots.dc.html` from the template canvas,
   - saves them into `skills/prototype-player/template/`,
   - runs `python3 tools/clean_template.py` (removes the private canvas link, canvas-only images and the canvas-only script address),
   - updates `references/config.md` and `SKILL.md` if a `features` switch or `cfg()` field was added,
   - bumps `version` in `.claude-plugin/plugin.json` and adds a line to `CHANGELOG.md`.
3. Commit, push, and tag the version (`git tag v0.2.0 && git push --tags`). Optionally attach the zipped `.plugin` to a GitHub release.

Users get it with `/plugin update prototype-player` (or by installing the new `.plugin` file).

## Rules

- Never ship device mockup images unless their licence allows sharing.
- Never ship anything brand-specific (names, colours, canvas links).
- A new player part = a new `features` switch, default on, documented in `references/config.md` and in the skill's Feature menu.

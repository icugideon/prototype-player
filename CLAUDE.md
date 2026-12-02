# prototype-player · house rules

A Claude plugin: one skill (`prototype-player`) that adds a clickable flow player to any Design canvas, built from the template bundled in this repo. Public, MIT.

## Workshop vs shelf

* Workshop: the "Prototype player · template" canvas (https://claude.ai/artifact/Cdx375F7ReD3LVN9PRuSMk). The player is improved and tested there first.
* Shelf: this repo. It only receives finished work from the workshop. Never design or fix the player by hand here; change the canvas, then publish.
* To ship: "publish the prototype player" (publish-prototype-player skill). Steps are in MAINTAINING.md.

## Layout

* `.claude-plugin/plugin.json` — name, version. `marketplace.json` — lets people install from this repo.
* `skills/prototype-player/SKILL.md` — what Claude does when someone says "make this flow playable".
* `skills/prototype-player/references/config.md` — every `cfg()` field and `features` switch.
* `skills/prototype-player/template/` — Main (player), Flow (example), Shots (Screenshots board). Copied from the canvas, then cleaned.
* `skills/prototype-player/vendor/` — html-to-image (MIT) + its licence.
* `tools/clean_template.py` — strips private links and canvas-only assets; fails if anything private is left.

## Rules

1. Run `python3 tools/clean_template.py` before every commit. It must print "Template is clean."
2. Never ship device mockup images (Apple or otherwise) or anything brand-specific or personal: no Ledigajobb names, colours, canvas links or people.
3. A new player part = a new `cfg().features` switch, default on. Document it in `references/config.md` and in the Feature menu in `SKILL.md` in the same change.
4. Never edit the ENGINE part of `template/Main.dc.html` here. Engine changes happen on the canvas.
5. A new canvas-only script goes to `vendor/` with its licence, loaded through a `/_blob/<MARKER>` the skill replaces. Open-source licences that allow sharing only.
6. Every change that ships bumps `version` in `plugin.json` (new part = minor, fix = patch) and adds a dated line to `CHANGELOG.md` in plain words.

## Checks before a commit

* Each `.dc.html` in `template/`: its `<script data-dc-script>` passes `node --check`, its `data-props` JSON parses.
* `claude plugin validate .claude-plugin/plugin.json` passes.
* README "What you get" still matches the features.

## Git

* Commit message: `prototype-player X.Y.Z: <what changed>`.
* Tag every release: `git tag vX.Y.Z && git push && git push --tags`.
* Ask Gideon before pushing or tagging.

## Related

* product-design-kit (separate repo) links to this plugin; it never carries its own copy. Don't edit the kit from here.

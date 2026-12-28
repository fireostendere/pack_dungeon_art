# Dungeon art library

## 3D figures (2026-12-28)

1133 baked parts and 480 stills of the game's 3D figures: 433 creatures, the heroes of 32 peoples,
and what heroes wear and hold (13 kinds of armour cut for 21 builds, weapons, shields, headwear,
masks, cloaks and jewellery), in [public/assets/figures/](public/assets/figures/). They are
sculpted, painted and baked by the game's own code (`src/lib/creatures3d` in
`fireostendere/dungeon_master`), without outside models or image generators. `manifest.json` lists
every file with its SHA-256; the game takes parts from here on demand. The folder is written whole
by `scripts/pack-figures.mjs` of the game, so do not edit it by hand.

## Silver Dragon Wyrmling (2026-10-25)

Added four original Codex/image_gen portraits: `01`–`03` normal and `04` YOLO
(the wyrmling has accidentally frozen its tiny tea kettle). The 512 × 512 WebP
avatars, original PNGs, visual briefs and provenance are included. See the
[batch receipt](creatures/imports/codex-2026-10-25-silver-dragon-wyrmling.json).
The catalog now indexes 8,744 raster images, including 5,764 creature portraits;
1,438 creature IDs are complete, 5 partial and 865 pending. This addition contains
no private campaign identifiers or plot text.

## ODM archive and live Codex additions (2026-10-24)

The hash audit in [imports/odm-art-audit-2026-10-24.json](imports/odm-art-audit-2026-10-24.json)
checked 4,176 image files from ODM source assets, local/server uploads, server media
and the generated-art cache. All are present by SHA-256: 1,908 unique missing
files were added without re-encoding (615 rasters and 1,293 SVG resources).
The library now indexes 8,740 raster images; SVG source/resources are stored alongside them.

OpenCode V2's `dnd_art` worker can publish original Codex-generated NPC/location
art under `public/assets/narrator/`, updating `art-index.json` atomically. The first
live verification portrait is included. Publication includes the image and neutral
provenance, without private campaign identifiers or plot text. Generation/ODM
integration lives in `fireostendere/custom_opencode`, not in this static repository.
Re-run `scripts/sync-odm-art.py --source <directory> --report <report.json>` to audit
another source, adding `--apply` to import missing original bytes.

## Verified creature batch 03 (2026-10-22)

Added 100 512x512 WebP portraits from verified Google Drive originals, covering 27 creature IDs (22 complete, 5 partial). Original PNG images and generation JSON remain on Drive. The asset catalog now has 5,760 creature images; 1,437 creature IDs are complete, 5 partial and 866 pending. See creatures/imports/google-drive-2026-10-22-batch-03.json. This changes only static art library resources, not gameplay integration.

## Google Drive location import

120 ready location images are now indexed; 100 scenes were added by this import. The full 288-archetype catalog and all previously published images are preserved. 1,247 base images remain pending. Source bytes were not re-encoded. Earlier delivery descriptions below describe the original import. This update adds static art resources only, not live gameplay integration.

## Item icons

2,124 original inventory icons, each a flat SVG with a 512 x 512 WebP render in [public/assets/item-icons/](public/assets/item-icons/), with English and Russian names:

- 882 designs of 376 base items. 253 kinds have three designs each (common, ornate, dark): every SRD weapon and armour piece, shields, helmets and gauntlets, clothes and robes, rings, amulets and diadems, staves, wands and focuses, instruments, tools, containers, food, and the ZEITGEIST guns and gadgets. 123 potions have one picture each (113 named potions, elixirs and oils, plus ten bottles for homebrew potions).
- 1,242 named magic items: every printed magic item except artifacts and one-per-world relics, drawn as its base kind under an aura of its theme and rarity.
- 112 aura layers (SVG only) to draw that enchantment over any base design.

See the [item collection](items/README.md) and the previews in [previews/items/](previews/items/).

## Imported collection

**8,124 ready images are available: 5,760 creature portraits, 120 NPC portraits, 120 location scenes and 2,124 item icons.**
The existing-art migration is complete. The larger generation catalog still contains pending entries; these are not ready artwork.

The files are stored individually under `public/assets/`, using their original
paths. `art-index.json` lists only images that are present in this commit, with
names, variants, styles, dimensions, byte lengths and hashes. Item icons also
carry the path and hash of their SVG source.

## Artwork and source attribution

This collection contains original AI-generated artwork, and original procedural vector item icons authored for the project. Available per-image
provenance and source citation URLs are included in the index. Bestiary references
identify creatures; they do not imply a license to publisher artwork. No new
copyright or third-party artwork license is asserted by this migration.

Image bytes are unchanged from the validated source collection. The imported
delivery contains 5,660 creature portraits, 120 location scenes, and 120 NPC portraits. Original
source material and backups are preserved separately.

Source repository: `fireostendere/dungeon_master`.
- Creature source branch: `assets/creature-avatars-2026-09-30`, commit `5e1285d213c4ab91bae8fc2e6f835fe27371ff20`.
- Location source branch: `assets/location-scenes-2026-10-02`, commit `5df5771ff6f7013b77efb1835587a6b2f359608b`.

The complete imported collection is indexed in `art-index.json`. Pending catalog entries are excluded.

## NPC portraits and resource packs

120 extracted NPC portraits (80 normal, 40 YOLO) are now available individually in [public/assets/npc-portraits/](public/assets/npc-portraits/). The [NPC collection](npc/README.md) contains the character roster, mapping index, six original [ZIP resource packs](packs/npc/) and [previews](previews/npc/). Their files are cataloged in art-index.json alongside creature and location art.

## Location scenes

20 existing location illustrations have been imported without changing their bytes. The [location catalog](public/assets/location-scenes/manifest.json) preserves 288 archetypes and a target of 1,367 illustrations. This import created no new AI-generated artwork. New generation tasks and layered scene authoring are documented in [locations/](locations/README.md). Each archetype carries an authored `visualSpec` (required, optional and forbidden features, spatial layout, environment and setting), and the pending queue in `locations/generation-plan.json` builds its prompts from it; see [locations/visual-authoring.md](locations/visual-authoring.md).

## Creature portraits

5,660 individual [creature portraits](public/assets/creature-avatars/) cover 1,415 creatures, with 3 normal variants and 1 YOLO variant each. The [catalog](public/assets/creature-avatars/manifest.json) preserves all 2,308 canonical IDs; 893 remain pending. Names, variants, metadata and provenance are linked from the common index. See the [Drive import report](creatures/imports/google-drive-2026-10-12.json). How to generate the pending ones is in [creatures/README.md](creatures/README.md#generating-the-pending-creatures).

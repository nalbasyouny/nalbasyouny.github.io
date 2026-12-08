# Iris stickers

Each sticker is one image in this folder plus one line in `stickers.json`.

- `file`  the image (transparent WebP or PNG, about 300 px tall)
- `label` the name shown on hover
- `pose`  the pose Iris takes: idle, hello, think, happy, wow, point, sleepy, sad
- `say`   Iris's short reply when a visitor sends it
- `keys`  words (separated by `|`) that make Iris answer with this sticker. Leave empty for none.

To change one of Iris's page poses, replace `img/iris-<pose>.webp` (same name).

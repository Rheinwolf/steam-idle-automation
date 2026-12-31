# Ludusavi Manifest – third-party data notice

Since version 3.8.2 the savegame tool can read save locations from the
**Ludusavi Manifest** (https://github.com/mtkennerly/ludusavi-manifest).

- The manifest is **not shipped** with this project. It is downloaded on demand
  from `https://raw.githubusercontent.com/mtkennerly/ludusavi-manifest/refs/heads/data/data/manifest.yaml`
  (or a URL you set in `savegame_ludusavi_url`), stored in the local SQLite cache
  (`ludusavi_manifest`) and refreshed weekly with an ETag check.
- Ludusavi Manifest code and format: **MIT License**, © 2020 Matthew T. Kennerly.
- Most of the data comes from **PCGamingWiki** (https://www.pcgamingwiki.com),
  licensed **CC BY-NC-SA 3.0** (https://creativecommons.org/licenses/by-nc-sa/3.0/).
  This project is free and non-commercial and does not change or redistribute the data.

The app shows this notice in the savegame window ("Advanced" section).

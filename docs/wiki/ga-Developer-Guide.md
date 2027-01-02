# Treoir d’fhorbróirí

## Leagan amach an stórais

| Conair | Ábhar |
|---|---|
| `src/steam_idle/` | Clár Python/Qt (comhéadan `app.py`, `scheduler.py`, `worker.py` + `steamworks.py` / `steamclient.py` = cluiche amháin, `library.py`, `freepackages.py`, uirlisí …) |
| `mobile/` | aip fóin (`android-native/` Kotlin, `ios-native/` Swift) |
| `tests/` | Tástálacha Python (`unittest`), leabharlanna bréige Steam in C |
| `packaging/` | Scripteanna PyInstaller/Inno Setup, cúntóirí tógála |
| `docs/` | `REMOTE_API.md`, aistriúcháin in `docs/i18n/<lang>/`, **an vicí seo in `docs/wiki/`** |
| `.github/workflows/` | `tests.yml`, `mac-files.yml`, `retry-macs.yml`, `release.yml`, `deploy.yml`, `audit.yml`, `wiki.yml` |

## Rith agus tástáil

```bat
set PYTHONPATH=src
python -m steam_idle.app                 :: an comhéadan
python -m steam_idle.worker --appid 480 --minutes 2
python -m unittest discover -s tests     :: úsáideann CI unittest – scríobh tástálacha mar unittest.TestCase
cd mobile\android-native && gradlew :app:testDebugUnitTest   :: the Android app
```

Priontálann an t-oibrí `STATUS starting|achievements|running|finished|stopped|error`; cóid scoir `0` críochnaithe/stoptha, `2` fadhb leabharlainne, `3` theip ar thúsú Steam.

## Rialacha an tionscadail

- Gach rud i m**Béarla**, móide 40 aistriúchán: `de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi id vi th bn ur es-419 pt-PT ms cs hu ro sv el bg da fi nb hr sk lt sl lv et ga`.
- Uimhir leagain chomhroinnte amháin in `VERSION`, `src/steam_idle/__init__.py`, `mobile/ios-native/project.yml`. Codanna dhá dhigit riamh (gan 2.10.0); rudaí beaga = céim phaiste.
- Gach leagan: iontrálacha in `CHANGELOG.md`, `CHANGELOG-Python.md` (agus `CHANGELOG-Mobile.md` má d’athraigh an aip fóin) móide a 40 aistriúchán.
- Úsáideann an stóras **IDanna réad SHA-256**: ní oibríonn `actions/checkout`, úsáideann na sreafaí oibre `git init --object-format=sha256`.
- Ná sábháil comhaid sonraí ach trí **safe_store** (`src/steam_idle/safe_store.py`): comhad sealadach uathúil, seiceáil, `.bak`, glas agus cumasc nuair a shábhálann roinnt clár (fuinneog, mód freastalaí). Sonraí tástála comhroinnte: `tests/fixtures/shared/`.

## Eisiúint

Tógann gach brú go `main` eisiúint amháin `v<VERSION>`: Setup/Portable Windows, `.dmg`/Portable macOS, `.AppImage`/`.tar.gz`/`.deb` Linux (x86_64 + arm64), `.apk` Android, `.ipa` iOS gan síniú, ZIP foinse agus pacáiste Docker GHCR. Leanann comhaid Mac agus iPhone tar éis na heisiúna (`mac-files.yml`).

Ní thógtar eisiúint ach tar éis don jab `verify` (`python -m unittest`) pas a fháil.

## SQLite (1.3.3)

Úsáideann an clár an SQLite atá pionnáilte in `third_party/sqlite` (coinníonn `VERSION.json` an leagan agus SHA3-256 gach comhaid ó sqlite.org). Glacann tógáil Windows na haipe Python `sqlite3.dll` oifigiúil an leagain sin. Éiríonn an jab CI *SQLite is the newest release* dearg nuair atá ceann níos nuaí ag sqlite.org: rith `python packaging/sqlite_latest.py --update` agus tiomnaigh `third_party/sqlite`.

## Taisce na bPacáistí saor in aisce de réir cineáil (1.3.4)

Ritheann cuardach an tsiopa uair amháin in aghaidh an chineáil ábhair (`stream_all_kinds` / `FreeScanOptions.onlyKind`), na cineálacha taispeánta ar dtús; cuirtear an scagaire i bhfeidhm ag taispeáint (`cached_kinds_view` / `filterAndSort`). Ritheann `cache_store` `wal_checkpoint` éighníomhach tar éis gach sábhála agus `TRUNCATE` ag dúnadh; comhaireann `info()` an chuid `items` mar iontrálacha agus gach ró mar mhéid.

## Setup réamhamhairc in aghaidh an pull request (1.3.5)

Tógann `.github/workflows/preview-setup.yml` an Setup x64, ansin an `…-Windows-Setup.exe` comhcheangailte le `installer_combo.iss` (fágtar na cláir ARM64 ar lár, ní chuireann an script leis iad ach nuair atá siad ann), ritheann sé féintástáil fhuinneog an Setup agus uaslódálann sé é mar an déantán `preview-windows-setup` (coinnithe 7 lá). Cealaíonn brú níos nuaí chuig an pull request céanna an tógáil níos sine.

## Cuir teanga leis (3.6.0)

Tá gach téacs den aip deisce in `languages/<code>.json`, comhad amháin in aghaidh na teanga, sórtáilte de réir ábhair. Ní theastaíonn aon chód ó theanga nua:

1. Déanann `python packaging/languages.py new <code> <name> <English name>` an comhad leis na téacsanna Béarla. Deir a chéad líne cad a thugtar ar an teanga agus cad a thugann na córais uirthi; níl aon liosta eile ann (3.6.5).
2. Aistrigh é agus fág gach rud idir `{curly brackets}` mar atá. Taispeánann `python packaging/languages.py open <code>` a bhfuil fós ar iarraidh.
3. `python packaging/languages.py write` agus ansin `check`. Cuireann sé seo an teanga leis na Setupanna freisin.
4. Baineann na haipeanna fóin, an eisínteacht bhrabhsálaí, na breiseáin, an vicí seo, an README agus na logaí athruithe leis freisin. Taispeánann `python packaging/language_complete.py <code>` a bhfuil ar iarraidh; ní thagann teanga amach ach nuair nach bhfuil aon rud. Canúint amháin (`dialect_of`) a dhéanann gan vicí, gan logaí athruithe agus gan an cheist sa Setup. Níl README dá chuid féin aige ach oiread: cuireann README a theanga in aithne é i gcúpla líne, agus insíonn an leathanach vicí `<language>-Dialects` an chuid eile.

## An vicí seo a choinneáil cothrom le dáta

Tá an vicí in **`docs/wiki/`** sa stóras. Cóipeálann an sreabhadh oibre `wiki.yml` go vicí GitHub é ar gach brú go `main` a bhaineann le `docs/wiki/`. **Ná cuir leathanaigh in eagar ar shuíomh an vicí** – forscríobhtar iad.

- Leathanaigh Bhéarla: `docs/wiki/<Page>.md`
- Aistriúcháin: `docs/wiki/<lang>-<Page>.md` (caithfidh ainmneacha leathanaigh vicí a bheith uathúil)
- Gach athrú ar ghné nó ar shocrú → nuashonraigh an leathanach Béarla **agus** na 40 aistriúchán sa pull request céanna.
- Seiceálann `tests/test_wiki.py` go bhfuil gach leathanach ann i ngach ceann de na 41 theanga agus go dtagraíonn naisc vicí do leathanaigh atá ann.

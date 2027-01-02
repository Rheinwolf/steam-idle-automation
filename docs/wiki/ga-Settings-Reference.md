# Tagairt socruithe

Stóráiltear gach socrú in `config.json` san fhillteán sonraí. Is é an t-ainm in `code` an eochair sa chomhad.

Ar scáileán leathan taispeánann leathanach na Socruithe a ghrúpaí i suas le trí cholún: Python ó thart ar 2100 px leithead fuinneoige (dhá cheann ó 1300 px). Coinníonn fuinneoga níos cúinge colún amháin.

## Ginearálta
| Eochair | Réamhshocrú | Brí |
|---|---|---|
| `api_key` | folamh | Eochair Steam Web API (roghnach, 32 carachtar) |
| `steam_id` | uathoibríoch | do SteamID64 17 ndigit |
| `language` | uathoibríoch | teanga an chláir: folamh = teanga an chórais (nó Béarla), nó ceann de na cinn seo: `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; i bhfeidhm tar éis atosú (1.4.0) |
| `language_autofetch` | air | Faigh teangacha atá ar iarraidh go huathoibríoch. An teanga roghnaithe, ceann atá as dáta tar éis nuashonraithe, agus teanga fóin a fhiafraíonn. Gan é seo, ach nuair a deir tú é. (3.6.0) |
| `setup_show` | `first` | Taispeáin an cúntóir socraithe: `first` (An chéad uair amháin), `always` (Ag gach tosú), `never` (Riamh). Téann sé trí na socruithe is tábhachtaí céim ar chéim. Tar éis tosú leis an ríomhaire nó tar éis nuashonraithe ní osclaíonn sé leis féin riamh. (2.9.1) |
| `steam_path` | uathoibríoch | Fillteán Steam |
| `steam_library` | `steamclient` | `steamclient` = `steamclient64.dll` Steam féin (molta); `game` = dífhabhtú: `steam_api64.dll` cluiche, nó ceann Steam féin. Déantar `steamclient` den sean-`auto` |
| `check_updates` | air | `update_mode` = `off`: Lorg leaganacha nua fós agus ná déan ach insint dom |
| `update_mode` | `load` | Nuashonruithe uathoibríocha: `off` = Múchta, `load` = Lódáil amháin, agus inis dom nuair atá an nuashonrú réidh (molta), `auto` = Suiteáil leis féin, leanann cluichí atá ag rith (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Lorg nuashonruithe nuair a thosaíonn an clár / Fad atá sé ag rith, lorg nuashonruithe: `every` = Arís agus arís eile tar éis tamaill (molta), `push` = A luaithe a thagann leagan amach (brú) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Féach gach (1–999) / Aonad: `minutes` = nóiméad, `hours` = uair an chloig, `days` = lá, `weeks` = seachtain, `months` = míonna (30 lá) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Brú: le bheith sábháilte, féach fós gach (uaireanta) / Brú: tar éis na teachtaireachta, fan am randamach suas le (soicindí) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Am maith: `unused` = Nuair nár úsáid mé an clár seo le tamall (molta), `away` = Nuair nach bhfuil duine ar bith ag an ríomhaire (gan luch, gan mhéarchlár), `no_games` = Nuair nach bhfuil cluiche ar bith ag rith anseo, `start` = Ach díreach tar éis don chlár tosú, `now` = Láithreach, a luaithe atá sé lódáilte / Fan an fad seo gan úsáid (nóiméid) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Ná suiteáil ach ag uaireanta áirithe den lá / Ó (uair, 0 go 23) / Go dtí (uair, 0 go 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Fógair é an fad seo roimhe (soicindí, 0 = ná fógair) / Ciallaíonn “Níos déanaí”: fiafraigh arís tar éis (uaireanta) / Inis dom ina dhiaidh sin cad a suiteáladh (1.7.7) |
| `qt_update_note` | `system` | Taispeáin fógraí nuashonraithe: `system` = Mar fhógra Windows, `window` = I bhfuinneog an chláir, `both` = An dá cheann. Má choinníonn Windows an fógra aige féin (múchta, seisiún fócais), feictear san fhuinneog é. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Cnaipe nuashonraithe sa bharra teidil / Cnaipe an loga athruithe sa bharra teidil (2.3.5) |
| `qt_title_click` | `now` | Cliceáil ar “Nuashonraigh go v…”: `now` = Nuashonraíonn sé láithreach, `window` = Taispeánann sé cad atá nua ar dtús (2.3.5) |
| `qt_update_card` | true | Cárta beag fad atá an fhuinneog imithe do nuashonrú. Deir sé go bhfuil nuashonrú ag rith. Ní thaispeántar é má bhí an fhuinneog folaithe nó íoslaghdaithe. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Ná suiteáil ach leaganacha atá amuigh le (uaireanta) ar a laghad / Fág an méid seo ama ar a laghad idir dhá nuashonrú uathoibríocha (uaireanta) (1.7.7) |
| `update_unfinished` | `previous` | Nuair atá an leagan is nuaí fós á thógáil: `previous` = Tóg an leagan críochnaithe is nuaí (molta), `wait` = Fan leis an leagan is nuaí, `early` = Tóg é a luaithe atá an comhad don ríomhaire seo ann (1.7.1) |
| `update_pending_minutes` | 15 | Fad atá leagan á thógáil, féach arís gach (nóiméad) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Teanga an loga athruithe (“” = Mar an gcéanna leis an gclár) / Loga athruithe: taispeáin an aip fóin freisin / Loga athruithe: taispeáin na línte faoi thástálacha nua freisin (1.7.1) |
| `update_back_updates` | “stay” | Nuashonruithe uathoibríocha tar éis íosghrádaithe: `stay` = Múchta, ach inis dom fós faoi leaganacha nua / `quiet` = Múchta, agus ná lorg leaganacha nua / `keep` = Fág mar atá siad (d’fhéadfadh siad an clár a tharraingt suas arís láithreach) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Cóipeáil socruithe agus liostaí roimh íosghrádú / Coinnigh an líon seo de na cóipeanna sin, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Tá cead ag Setup a thosaíonn tú féin an clár a nuashonrú fad atá sé ag rith: leanann cluichí, atosaíonn an clár leis féin. Múchta: fiafraíonn an Setup agus dúnann sé an clár ar dtús, mar a rinne sé roimhe seo. Stopann na cluichí ansin. / Fan an fad seo leis an Setup ar a mhéad (nóiméid), 1–60 (1.7.3) |
| `autostart` | múchta | tosaigh leis an ríomhaire (iontráil logála isteach amháin in aghaidh an eagráin) |
| `autostart_resume` | air | tar éis atosaithe, lean ar aghaidh leis na móid a bhí ag rith |
| `autostart_minimized` | air | tosaigh íoslaghdaithe nuair a thosaítear leis an ríomhaire é |
| `autostart_delay` | 60 | soicindí le fanacht tar éis logáil isteach sula leantar ar aghaidh (0–900); fanann sé le Steam freisin |
| `start_order` | `staged` | `staged` = an fhuinneog agus an forbhreathnú ar dtús, an chuid eile ceann i ndiaidh a chéile, `together` = gach rud in aon turas (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: soicindí le fanacht tar éis don fhorbhreathnú a bheith ann (0–120) |
| `start_pause_seconds` | `2` | `staged`: soicindí idir dhá chuid (0–60) |
| `start_limit_seconds` | `90` | `staged`: lean ar aghaidh gan an forbhreathnú tar éis an oiread sin soicindí (10–600) |
| `start_pages` | `quiet` | Leathanaigh taobh thiar den fhorbhreathnú: `quiet` = Tóg iad i nóiméad ciúin tar éis an tosaithe (molta) · `needed` = Ach nuair a osclaím iad (sábhálann cuimhne) · `together` = Gach ceann acu sula bhfeictear an fhuinneog (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Caithfidh an luch a bheith socair an fad seo roimh an gcéad leathanach eile (soicindí) (0–30) (2.5.6) |
| `close_action` | fiafraigh | cad a dhéanann X na fuinneoige: `ask`, `tray` (lean ag rith in aice leis an gclog) nó `quit` |
| `minimize_to_tray` | múchta | folaíonn an cnaipe íoslaghdaithe an fhuinneog in aice leis an gclog freisin |
| `tray_always` | air | Taispeáin an deilbhín in aice leis an gclog i gcónaí fad atá an clár ag rith (1.8.7) |
| `tray_keep_shown` | air | Coinnigh an deilbhín air i socruithe an tascbharra (2.7.0) |
| `remember_window` | air | oscail arís ar an monatóir, san áit agus sa mhéid chéanna, uasmhéadaithe/lánscáileáin mar an uair dheireanach |
| `stop_all_buttons` | `both` | Cnaipí san fhuinneog (1.9.7): `both` = An dá cheann (molta) / `stop` = “Stop gach rud” amháin / `quit` = “Stop gach rud agus scoir” amháin / `none` = Ceann ar bith (fós sa roghchlár in aice leis an gclog) |
| `stop_all_hold` | `manual` | Tosuithe uathoibríocha ina dhiaidh sin: `manual` = Ina dtost go dtí go dtosaím rud éigin (molta) / `minutes` = Ina dtost ar feadh tréimhse socraithe / `none` = Ceadaithe láithreach (d’fhéadfadh sceideal tosú arís) |
| `stop_all_hold_minutes` | 60 | Nóiméid scíthe |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Cad a stopann “Stop gach rud”: `playtime` = Am imeartha / `achievements` = Éachtaí / `free` = Pacáistí saor in aisce / `cards` = Cártaí trádála / `tools` = Margadh, eochracha agus glanadh ceadúnas / `events` = Cúntóir imeachtaí / `pictures` = Pictiúir an tsiopa á lódáil / `scans` = Cuardaigh (catalóg, liosta saor in aisce, praghsanna, liosta mianta) |
| `stop_all_ask` | `never` | Fiafraigh roimh stopadh: `never` = Riamh, is leor cliceáil amháin (molta) / `running` = Ach fad atá rud éigin ag rith / `always` = I gcónaí |
| `stop_quit_ask` | `never` | Fiafraigh roimh stopadh agus scor: `never` = Riamh, is leor cliceáil amháin (molta) / `running` = Ach fad atá rud éigin ag rith / `always` = I gcónaí |
| `stop_quit_wait_seconds` | 15 | Soicindí a fhaigheann cluichí chun críochnú go glan le linn scoir |
| `stop_quit_resume` | air | Leanann an chéad tosú uathoibríoch eile ar aghaidh leis an méid a bhí ag rith |
| `stop_quit_server` | air | Críochnaigh mód freastalaí atá ag rith sa chúlra freisin |
| `ui_window` | `qt` | Python (1.5.8 go 2.2.7): cén fhuinneog a osclaíodh. Gan éifeacht ó 2.2.8, níl ann ach an fhuinneog Qt |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): dearadh, dathanna féin agus an solas reatha (áit, stíl, dathanna, luas, leithead …) |
| `rgb_sync` (2.0.9) | múchta | Python: Sioncronaigh soilsiú an ríomhaire leis an aip. Turgnamhach: gan tástáil fós le fíorghléasanna RGB. Cibé acu an oibríonn sé duit nó nach n-oibríonn, inis dúinn i GitHub issue. |
| `rgb_source` | `auto` | Nasc: `auto` = Uathoibríoch: OpenRGB, nó Windows, `openrgb` = OpenRGB amháin, `windows` = Windows Dynamic Lighting amháin |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Seoladh an fhreastalaí OpenRGB / Port an fhreastalaí OpenRGB |
| `rgb_effect` | `app` | Éifeacht: `app` = Mar atá san fhuinneog, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Dathanna: `app` = Mar atá san fhuinneog, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Conas a scaiptear an solas: `device` = Taispeánann gach gléas cuairt iomlán, `chain` = Ritheann solas amháin trí gach gléas, `same` = Gach lampa sa dath céanna |
| `rgb_when` | `always` | Cathain a lasann an ríomhaire: `always` = I gcónaí, `window` = Ach fad atá an fhuinneog seo chun tosaigh, `games` = Ach fad atá cluichí ag rith |
| `rgb_brightness` | 100 | Gile (céatadán), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Soicindí in aghaidh an chuairte (0 = mar atá san fhuinneog) / Pictiúir sa soicind (30 molta) |
| `rgb_reverse` / `rgb_restore` | múchta / air | Rith sa treo eile / Cuir an seansoilsiú ar ais ina dhiaidh sin |
| `rgb_skip` | [] | Gléasanna a ghlacann páirt: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): scrollú mín, stop ar rónna iomlána, rónna in aghaidh céim an rotha, airde ró, méid téacs |
| `qt_font` | `""` | Clónna – Cló an téacs (3.6.1) |
| `qt_font_title` | `""` | Clónna – Cló na gceannteideal (3.6.1) |
| `qt_font_list` | `""` | Clónna – Cló na liostaí (3.6.1) |
| `qt_font_mono` | `""` | Clónna – Cló an chóid agus na ndigití reatha (3.6.1) |
| `font_folders` | `[]` | Clónna – D’fhillteáin féin (3.6.1) |
| `font_web` | air | Clónna – Taispeáin clónna saor in aisce is féidir a lódáil (3.6.1) |
| `font_shuffle` | `false` | Clónna – Athraigh an cló go randamach (3.6.6) |
| `font_shuffle_every` | `1` | Clónna – Athraigh gach (3.6.6) |
| `font_shuffle_unit` | `"days"` | Clónna – Aonad (3.6.6) |
| `font_shuffle_from` | `"program"` | Clónna – As cé na clónna (3.6.6) |
| `font_shuffle_parts` | `"one"` | Clónna – Cad a athraíonn (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Clónna – Cé na cineálacha (3.6.6) |
| `font_shuffle_start` | `false` | Clónna – Ag gach tosú den chlár freisin (3.6.6) |
| `font_shuffle_fair` | `true` | Clónna – Gan aon cheann faoi dhó sula mbíonn seal ag gach ceann (3.6.6) |
| `font_shuffle_tell` | `true` | Clónna – Abair go hachomair cén cló atá ann anois (3.6.6) |
| `font_favourites` | `[]` | Clónna – Ceanáin (3.6.6) |
| `font_sample` | `""` | Clónna – Do théacs tástála (3.6.6) |
| `font_sample_size` | `22` | Clónna – Do théacs tástála (px) (3.6.6) |
| `font_sample_list` | `false` | Clónna – Sa liosta freisin (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): zúmáil na liostaí agus na fuinneoige iomláine ina céatadán, roghchlár lena n-ainmneacha |
| `qt_zoom_snap` | `true` | Léimeann céimeanna zúmála go rónna iomlána (molta) (3.0.5) |
| `qt_zoom_rows` | `1` | Rónna breise nó níos lú in aghaidh na céime zúmála (1 molta), 1–5 (3.0.5) |
| `review_top` | 8 | Athbhreithniú na bliana: Cluichí ar an liosta dualgais (3–12) (Python, 1.9.8) |
| `review_ach_runs` | air | Athbhreithniú na bliana: Comhair rití nach ndéanann ach éachtaí a dhíghlasáil (Python, 1.9.8) |
| `review_names` | air | Athbhreithniú na bliana: Taispeáin ainmneacha cluichí (i bpictiúir shábháilte freisin) (Python, 1.9.8) |
| `review_humor` | air | Athbhreithniú na bliana: Litir mholta le caochadh súl (Python, 1.9.8) |
| `review_animate` | air | Athbhreithniú na bliana: Bogann leathanaigh agus stampa (Python, 1.9.8) |
| `review_remind` | air | Athbhreithniú na bliana: Tarraing aird air timpeall na hAthbhliana (Python, 1.9.8) |
| `review_steam` | air | Athbhreithniú na bliana: Leathanach le huimhreacha Steam Replay. Iarrann sé do Replay ar Steam nuair a osclaíonn tú athbhreithniú na bliana. Ní shábháiltear aon chuid de. (2.6.8) |
| `review_steam_compare` | air | Athbhreithniú na bliana: Taispeáin uimhreacha na haipe féin in aice leis (2.6.8) |
| `review_steam_months` | air | Athbhreithniú na bliana: Uaireanta sa mhí, comhairthe ag Steam (2.6.8) |
| `review_steam_top` | 5 | Athbhreithniú na bliana: Na cluichí is mó a imríodh, comhairthe ag Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Athbhreithniú na bliana: Oscail leathanach Steam féin: `browser` = sa bhrabhsálaí, `steam` = i Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / air | Python: Mothú an tsleamhnaithe: `direct` = Tosaíonn láithreach, críochnaíonn go réidh (molta), `soft` = Tosaíonn agus críochnaíonn go réidh / Coinnigh rónna tarraingthe réidh (scrollú níos míne, molta) (1.7.2) |
| `row_numbers` | air | Python: Uimhrigh rónna na liostaí cluichí (treoir amháin le linn scrollaithe, ní shórtálann sé aon rud) (1.7.6) |
| `test_appid` | 480 | cluiche don chnaipe tástála |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | air / múchta / múchta | Fiafraigh roimh athrú / Taispeáin ainmneacha logála isteach / Ceadaigh cuntais gan logáil isteach i gcuimhne freisin (iarrann Steam an pasfhocal ansin) |
| `account_after` | `none` (`same`, `last`) | Cuntais Steam – Tar éis an athraithe: `none` = Ná tosaigh aon rud, `same` = Lean ar aghaidh leis an rud a bhí ag rith roimhe sin, `last` = Tosaigh an rud a bhí ag rith go deireanach ar an gcuntas sin |
| `account_parts` | `lists, free, targets, library` | Ar leithligh do gach cuntas: `lists` = Cluichí críochnaithe, `free` = Stair na bPacáistí saor in aisce, `targets` = Socruithe ama imeartha agus éachtaí, `library` = Eisiaimh agus scagairí leabharlainne |
| `account_start_steam` / `account_silent` / `account_go_online` | air / air / air | Tosaigh Steam arís ina dhiaidh sin / Tosaigh Steam íoslaghdaithe / Múch mód as líne Steam don chuntas |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | múchta / 60 / 120 / 10 | Cuir deireadh le Steam le fórsa mura ndúnann sé (d’fhéadfadh sábhálacha scamaill a bheith neamhiomlán) / Soicindí le fanacht go dtí go mbeidh Steam dúnta / Soicindí le fanacht leis an logáil isteach / Cúltacaí le coinneáil (0 = iad uile) |
| `shots_show` | `all` | Seatanna scáileáin: `all` = Gach pictiúr, `local` = Cinn nach bhfuil uaslódáilte amháin, `uploaded` = Cinn uaslódáilte amháin, `unlisted` = Cinn atá ar iarraidh ó liosta Steam amháin |
| `shots_sort` | `newest` | Seatanna scáileáin – Ord: `newest` = Is nuaí ar dtús, `oldest` = Is sine ar dtús, `largest` = Is mó ar dtús, `smallest` = Is lú ar dtús |
| `shots_double` / `workshop_double` | `open` / `web` | Déchliceáil: `open` = Oscailte, `folder` = Oscail an fillteán, `steam` = Bainisteoir seatanna scáileáin Steam / `web` = Leathanach Ceardlainne, `steam` = Oscail in Steam, `folder` = Oscail an fillteán |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / air / múchta | Leithead an réamhamhairc i bpicteilíní / Léigh nuair a osclaítear an leathanach / Taispeáin gach cuntas Steam ar an ríomhaire seo |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / air / air | Easpórtáil: `zip` = Comhad ZIP amháin, `folder` = Fillteán / Ainmnigh comhaid de réir cluiche agus dáta / Fillteán amháin in aghaidh an chluiche |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Pictiúir a chur leis: `file` = Úsáid dáta an chomhaid, `now` = Úsáid dáta an lae inniu / Cáilíocht JPG i gcéatadán / An taobh is faide i bpicteilíní (0 = chomh mór agus a cheadaíonn Steam) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Fillteán cúltacaí / Cúltacaí le coinneáil (0 = iad uile) |
| `workshop_show` / `workshop_titles` | `all` / air | Ceardlann: `all` = Gach mír, `outdated` = Le nuashonrú ag fanacht amháin, `problems` = Le fadhb amháin, `orphan` = Cluichí nach bhfuil suiteáilte amháin / Fiafraigh de Steam faoi ainmneacha agus na leaganacha is nuaí |
| `event_mode` | `remind` (`off`, `auto`) | Imeachtaí Steam – Cad atá ceadaithe don aip: `off` = Dada, `remind` = Cuir i gcuimhne dom amháin (ní athraíonn sé aon rud ar Steam), `auto` = Dul tríd an gciú agus míreanna saor in aisce a thógáil go huathoibríoch |
| `event_queue_type` | `new` (`soon`, `releases`) | Imeachtaí Steam – Cén ciú: `new` = Nua duitse, `soon` = Ag teacht go luath, `releases` = Gach eisiúint nua |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | air / múchta / air / air / air | Imeachtaí Steam – Téigh tríd an gciú fionnachtana nuair a thugann an díolachán rud éigin air / Gan díolachán freisin (ní thugann sé aon rud) / Tóg greamán saor in aisce an lae, má tá ceann ag an díolachán / Teachtaireacht ar an ríomhaire seo / Teachtaireacht ar an bhfón |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Imeachtaí Steam – Uaireanta idir dhá sheiceáil [1–48] / Ná roimh an uair seo den lá (0–23) [0–23] / Ciúnna in aghaidh an lae ar a mhéad [1–10] / Sos in aghaidh an chluiche i soicindí [1–60] / Fógair an líon seo laethanta roimh ré (0 = ag an tús amháin) [0–14] / Tabhair rabhadh an líon seo laethanta roimh an deireadh (0 = riamh) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Imeachtaí Steam – Inis dom faoi: `sale` = Tús díolacháin mhóir, `open` = Míreanna fós oscailte inniu, `ending` = Deireadh díolacháin agus míreanna oscailte, `awards` = Steam Awards, `nextfest` = Next Fest le taispeántais saor in aisce, `fest` = Féilte téama |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | air / air / air / air / air | Cluichí saor in aisce i siopaí eile – Lorg cluichí saor in aisce i siopaí eile / Féach arís go gairid tar éis do chluiche fógartha tosú / Taispeáin cluichí fógartha freisin / Teachtaireacht ar an ríomhaire seo / Teachtaireacht ar an bhfón |
| `gw_stores` | `epic, gog, prime` | Cluichí saor in aisce i siopaí eile – Siopaí: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Cluichí saor in aisce i siopaí eile – Inis dom faoi: `new` = cluichí nua saor in aisce, `ending` = tairiscintí a chríochnaíonn go luath, `next` = cluichí fógartha |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Cluichí saor in aisce i siopaí eile – Féach gach (uair an chloig) [1–168] / “Críochnaíonn go luath” ó (uaireanta roimh an deireadh) [1–72] |
| `gw_prime_days` | 34 | Cluichí saor in aisce i siopaí eile – Coinnigh cluichí Prime sa liosta ar feadh (laethanta) [7–120]. Ní ainmníonn Amazon ach an lá a dtosaíonn cluiche, riamh an deireadh. Tar éis an líon seo laethanta fágann an cluiche an liosta; b’fhéidir go bhfuil sé ar fáil fós. |
| `gw_extras` / `gw_hide_done` | múchta / múchta | Cluichí saor in aisce i siopaí eile – Taispeáin breiseáin saor in aisce (DLC) freisin / Folaigh cluichí atá agam cheana |
| `gw_country` | – | Cluichí saor in aisce i siopaí eile – Tír an tsiopa. Dhá litir, socraíonn siad an t-airgeadra (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | air / air / air / air | Féilire eisiúintí – Coinnigh súil ar dhátaí eisiúna an liosta mianta / Féach arís go gairid tar éis uair bheartaithe eisiúna / Teachtaireacht ar an ríomhaire seo / Teachtaireacht ar an bhfón |
| `cal_tell` | `soon, out, moved, dated` | Féilire eisiúintí – Inis dom faoi: `soon` = Is gearr go n-eiseofar é, `out` = Amuigh anois, `moved` = Bogadh dáta, `dated` = Fógraíodh dáta |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Féilire eisiúintí – Cuir i gcuimhne dom an líon seo laethanta roimhe [1–60] / Meabhrúchán breise, laethanta roimhe (0 = dada) [0–180] / Gan meabhrúcháin roimh (uair) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | air / air / air / air | Féilire eisiúintí – DLCanna, fuaimrianta agus bogearraí freisin / Eisiúintí Early Access freisin / Cluichí nach bhfuil ach mí, ráithe nó bliain acu freisin / Cluichí gan dáta ar bith freisin |
| `cal_hours` / `cal_past_days` | 12 / 30 | Féilire eisiúintí – Féach gach (uair an chloig) [1–168] / Coinnigh cluichí eisithe ar an liosta ar feadh (laethanta) [0–365] |
| `cal_view` | `month` | Féilire eisiúintí – Osclaíonn an féilire mar: `month` = Mí, `list` = Liosta |
| `cal_week` | `auto` | Féilire eisiúintí – Tosaíonn an tseachtain ar an: `auto` = Mar atá i do chóras, `monday` = Luan, `sunday` = Domhnach |
| `gn_on` | air | Nuacht do chluichí – Bailigh nuacht mo chluichí (3.2.4) |
| `gn_games` | `all` | Nuacht do chluichí – Féach ar: `all` = gach cluiche sa leabharlann / `played` = cluichí atá imeartha agam / `recent` = cluichí na coicíse seo caite (3.2.4) |
| `gn_notify` | `star` | Nuacht do chluichí – Inis dom faoi nuacht ó: `off` = cluiche ar bith / `star` = cluichí a bhfuil réalta acu / `recent` = cluichí na coicíse seo caite agus cinn a bhfuil réalta acu / `played` = gach cluiche atá imeartha agam / `all` = gach cluiche (3.2.4) |
| `gn_tell` | `patch, news` | Nuacht do chluichí – Inis dom faoi: `patch` = Nótaí paiste / `news` = Nuacht / `press` = Preas (3.2.4) |
| `gn_hours_recent` | 6 | Nuacht do chluichí – Cluichí a bhfuil réalta acu agus cinn na coicíse seo caite: gach (uair an chloig) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Nuacht do chluichí – Cluichí eile atá imeartha agam: gach (uair an chloig) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Nuacht do chluichí – An chuid eile go léir: gach (uair an chloig) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Nuacht do chluichí – Ceisteanna chuig Steam in aghaidh na huaire ar a mhéad [10–1200] (3.2.4) |
| `gn_pause` | 2 | Nuacht do chluichí – Sos idir dhá cheist (soicindí) [1–60] (3.2.4) |
| `gn_each` | 5 | Nuacht do chluichí – Postálacha is nuaí in aghaidh an chluiche [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Nuacht do chluichí – Fágann postálacha an liosta tar éis (laethanta) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Nuacht do chluichí – Bailigh nuacht d’aon teachtaireacht amháin (nóiméid, 0 = láithreach) [0–1440] (3.2.4) |
| `gn_press` | múchta | Nuacht do chluichí – Ailt ón bpreas freisin (3.2.4) |
| `gn_guess` | air | Nuacht do chluichí – Comhairtear teidil mar “Update 1.2” mar nótaí paiste, fiú gan marc Steam (3.2.4) |
| `gn_translate` | air | Nuacht do chluichí – Taispeáin an téacs aistrithe nuair atá ceann ann (3.2.4) |
| `gn_open_reads` | air | Nuacht do chluichí – Marcálann oscailt postáil mar léite (3.2.4) |
| `gn_unread` | múchta | Nuacht do chluichí – Tosaigh le postálacha neamhléite amháin (3.2.4) |
| `gn_view` | `all` | Nuacht do chluichí – Taispeáin ar dtús: `all` = Gach rud / `patch` = Nótaí paiste / `news` = Nuacht / `press` = Preas (3.2.4) |
| `gn_desktop` | air | Nuacht do chluichí – Teachtaireacht ar an ríomhaire seo (3.2.4) |
| `gn_phone` | air | Nuacht do chluichí – Teachtaireacht ar an bhfón (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | air / air / air | Sreang rabhaidh – Coinnigh súil ar an am imeartha (molta) / Inis dom nuair nach gcuireann Steam aon am imeartha leis / Inis dom nuair a thaispeánann an aip agus Steam uaireanta éagsúla |
| `tripwire_minutes` | 120 | Sreang rabhaidh – Nóiméid gan am imeartha nua roimh aláram (30–1440, molta 120) |
| `tripwire_diff_hours` | 3 | Sreang rabhaidh – Difríocht cheadaithe in uaireanta (0.5–100, molta 3) |
| `tripwire_check_minutes` | 10 | Sreang rabhaidh – Fiafraigh de Steam gach … nóiméad (5–120, molta 10) |
| `tripwire_confirm` | 3 | Sreang rabhaidh – Seiceálacha as a chéile roimh aláram (1–20, molta 3) |
| `tripwire_repeat_hours` | 24 | Sreang rabhaidh – Cuir an fhadhb chéanna i gcuimhne dom tar éis … uair (0 = riamh, molta 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | air / air / air / air | Sreang rabhaidh – Foghlaim cé chomh déanach is a thuairiscíonn Steam de ghnáth, agus fan níos faide más gá (molta) / Inis dom nuair atá sé ceart arís freisin / Teachtaireacht ar an ríomhaire seo / Teachtaireacht ar an bhfón |
| `tripwire_restart` | air | Sreang rabhaidh – Críochnaigh agus atosaigh cluiche nach gcomhaireann Steam a thuilleadh (2.8.6) |
| `tripwire_catch_up` | air | Sreang rabhaidh – Déan suas an t-am atá ar iarraidh ag Steam (2.8.6) |
| `tripwire_tries` | 2 | Sreang rabhaidh – Iarrachtaí in aghaidh an chluiche sula ngéilleann an aip (2.8.6) |
| `tripwire_done_minutes` | 30 | Sreang rabhaidh – Cluichí críochnaithe: fritháireamh ceadaithe i nóiméid (2.8.6) |
| `tripwire_ignore` | folamh | Sreang rabhaidh – Ná seiceáil na cluichí seo riamh (AppIDanna, scartha le camóga) |
| `dice_state` | `any` | Cad a imreoidh mé inniu? – Cé na cluichí (2.8.0): `any` = gach ceann, `new` = gan imirt i ndáiríre riamh, `started` = tosaithe, `forgotten` = dearmadta |
| `dice_players` | `any` | Cad a imreoidh mé inniu? – Cé a imríonn: `any` = is cuma, `solo` = i d’aonar, `coop` = le chéile (comhoibriú), `couch` = ar aon tolg amháin, `multi` = il-imreoirí |
| `dice_installed` / `dice_genres` | `any` / `[]` | Cad a imreoidh mé inniu? – Suiteáilte: `any`, `yes`, `no` / Seánra |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Cad a imreoidh mé inniu? – Críochnaithe i … uair ar a mhéad [0–500] / Críochnaithe i … uair ar a laghad [0–500] / … % léirmheasanna dearfacha ar a laghad [0–100]; 0 = is cuma |
| `dice_count` | 1 | Cad a imreoidh mé inniu? – Cluichí in aghaidh an chaithimh [1–6] |
| `dice_weight` | `equal` | Cad a imreoidh mé inniu? – Tagann aníos níos minice: `equal` = gach ceann mar a chéile, `new` = is ar éigean imeartha, `reviews` = léirmheasanna maithe, `short` = críochnaithe go tapa, `forgotten` = gan lámh leo le fada |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Cad a imreoidh mé inniu? – “Gan imirt i ndáiríre riamh” suas go … uair [0–100] / “Dearmadta” tar éis … lá gan imirt [1–3650] / Ná déan na … moladh deireanacha arís [0–500] |
| `dice_real` / `dice_free` / `dice_family` | air / air / air | Cad a imreoidh mé inniu? – Ná comhair ach fíorimirt: bain an t-am a d’idláil an aip seo / Cluichí saor in aisce freisin / Cluichí theaghlach Steam freisin |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | múchta / múchta / múchta / múchta / múchta / air | Cad a imreoidh mé inniu? – Cláir freisin / Uirlisí freisin / Taispeántais freisin / Fuaimrianta agus breiseáin eile freisin / Cluichí a bhfuil a sonraí ar iarraidh freisin / Lig don dísle rolladh |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Áireamhán breith suas – M’uaireanta sa lá (3.0.8): `nonstop` = ó dhubh go dubh, `weeks` = mar a bhí le coicís anuas, `own` = uimhir féin [1–24] |
| `chase_lead` | 1 | Áireamhán breith suas – An líon seo uaireanta chun tosaigh = scoite |
| `chase_still` / `chase_same` / `chase_nonstop` | air / air / air | Áireamhán breith suas – Taispeáin na cásanna seo: Má stopann siad / Má leanann siad mar a bhí / Má ritheann siad 24/7 é |
| `chase_sort` | `hours` | Áireamhán breith suas – Ord: `hours` = is mó uaireanta ar dtús, `soon` = is luaithe scoite ar dtús |
| `chase_refresh_hours` | 12 | Áireamhán breith suas – Léigh próifílí poiblí arís tar éis … uair (0 = leis an gcnaipe amháin) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Áireamhán breith suas – Aimsigh cluiche (AppID) / Imreoir |
| `dice_conds` / `dice_match` | `[]` / `all` | Cad a imreoidh mé inniu? – Coinníollacha féin / Oireann cluiche má chomhlíonann sé: `all` = gach coinníoll, `any` = coinníoll amháin ar a laghad |
| `dice_never` / `dice_last` | `[]` / `[]` | Cad a imreoidh mé inniu? – Gan moladh riamh (AppIDanna) / Ná déan na … moladh deireanacha arís (AppIDanna) |
| `awake_on` | air | Codladh an ríomhaire – Coinnigh an ríomhaire ina dhúiseacht fad atá rud éigin ag rith (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Codladh an ríomhaire – Coinnigh ina dhúiseacht do: `playtime` = Am imeartha, `achievements` = Éachtaí, `free` = Pacáistí saor in aisce, `cards` = Bailiú cártaí |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | múchta / air / múchta / múchta | Codladh an ríomhaire – Coinnigh an scáileán air freisin / Fad atá rud éigin ag fanacht freisin (cluiche féin, sceideal, idirlíon, Steam) / Fad nach bhfuil sé ach ag fanacht le cluichí nua freisin / Ar an gceallra freisin |
| `awake_battery_min` | 30 | Codladh an ríomhaire – Ar an gceallra ach síos go (faoin gcéad) [5–100] |
| `inv_on` | múchta | Dofheicthe do chairde – Folaigh mé ó chairde fad atá cluichí á n-idláil (3.2.9) |
| `inv_status` | `invisible` | Dofheicthe do chairde – Stádas le linn idlála: `invisible` = Dofheicthe, leanann an comhrá ag obair (molta) / `offline` = As líne, gan chomhrá (3.2.9) |
| `inv_after` | `before` | Dofheicthe do chairde – Stádas ina dhiaidh sin: `before` = Mar a bhí (molta) / `online` = Ar líne / `away` = As láthair / `busy` = Gnóthach / `nothing` = Fan folaithe (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Dofheicthe do chairde – Folaigh mé le linn: `playtime` = Am imeartha / `achievements` = Éachtaí / `cards` = Bailiú cártaí (3.2.9) |
| `inv_paused` | air | Dofheicthe do chairde – Fan folaithe fad atá na cluichí ar sos (3.2.9) |
| `inv_own` | múchta | Dofheicthe do chairde – Taispeáin mé fad atá mé féin ag imirt cluiche (3.2.9) |
| `inv_delay` | 60 | Dofheicthe do chairde – Tar ar ais tar éis an chluiche dheireanaigh (soicindí) [0–3600] (3.2.9) |
| `inv_respect` | air | Dofheicthe do chairde – Ná bain le mo stádas má d’athraigh mé é idir an dá linn (3.2.9) |
| `inv_strict` | múchta | Dofheicthe do chairde – Ná tosaigh cluichí go dtí go bhfuil mé folaithe (3.2.9) |
| `inv_window` | múchta | Dofheicthe do chairde – Ag uaireanta áirithe amháin (3.2.9) |
| `inv_from` | 8 | Dofheicthe do chairde – Ó (uair) [0–23] (3.2.9) |
| `inv_to` | 18 | Dofheicthe do chairde – Go dtí (uair) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Dofheicthe do chairde – Teachtaireacht ar an ríomhaire agus ar an bhfón: `trouble` = Ach má théann rud éigin amú / `all` = Gach uair / `none` = Riamh (3.2.9) |
| `after_action` | `none` | Codladh an ríomhaire – Nuair atá gach rud críochnaithe: `none` = Fanacht ar siúl, `sleep` = Dul a chodladh, `hibernate` = Dul chun geimhridh, `shutdown` = Múchadh |
| `after_parts` | `playtime, achievements, free, cards` | Codladh an ríomhaire – Caithfidh siad seo a bheith críochnaithe |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Codladh an ríomhaire – Gan duine ag an luch ná an méarchlár ar feadh (nóiméid, 0 = ná féach) [0–240] / Comhaireamh síos chun é a chealú (soicindí) [30–3600] / Fanann “Níos déanaí” (nóiméid) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | múchta / air / múchta | Codladh an ríomhaire – Comhairtear deireadh uaireanta sceidil mar chríochnaithe / Fan fad atá clár eile ag coinneáil an ríomhaire ina dhúiseacht (scannán, íoslódáil) / Gach uair (murach sin uair amháin, ansin fanann sé ar siúl arís) |
| `after_window` / `after_from` / `after_to` | múchta / 22 / 7 | Codladh an ríomhaire – Ag uaireanta áirithe amháin / Ó (uair) / Go dtí (uair) |
| `after_desktop` / `after_phone` | air / air | Codladh an ríomhaire – Teachtaireacht ar an ríomhaire seo / Teachtaireacht ar an bhfón |
| `cost_on` | air | Costais leictreachais – Taispeáin na costais leictreachais (3.0.9) |
| `cost_watts` | 60 | Costais leictreachais – Tarraingt chumhachta an ríomhaire le linn na hidlála (vatanna) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Costais leictreachais – Praghas in aghaidh an kWh [0–10000] / Airgeadra (3.0.9) |
| `cost_anyway` | `never` | Costais leictreachais – An mbeadh an ríomhaire ar siúl ar aon nós?: `never` = Ní bheadh, ní ritheann sé ach don idláil, `hours` = Bheadh, ag uaireanta áirithe, `always` = Bheadh, i gcónaí (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Costais leictreachais – Ar siúl ar aon nós ó (uair) / Ar siúl ar aon nós go dtí (uair) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Costais leictreachais – Ar na laethanta seo: `0` = Luan, `1` = Máirt, `2` = Céad, `3` = Déar, `4` = Aoine, `5` = Sath, `6` = Domh (3.0.9) |
| `cost_extra_watts` | 5 | Costais leictreachais – Tarraingt bhreise na hidlála fad atá an ríomhaire ar siúl ar aon nós (vatanna) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Costais leictreachais – Cad a chomhairtear: `playtime` = Am imeartha, `achievements` = Éachtaí (3.0.9) |
| `cost_main` | `month` | Costais leictreachais – Uimhir mhór: `today` = Inniu, `week` = Na 7 lá deireanacha, `month` = An mhí seo, `year` = An bhliain seo, `all` = Gach a taifeadadh (3.0.9) |
| `cost_night` | múchta | Costais leictreachais – Dara praghas ag uaireanta áirithe (ráta oíche) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Costais leictreachais – Dara praghas in aghaidh an kWh [0–10000] / Dara praghas ó (uair) / Dara praghas go dtí (uair) (3.0.9) |
| `net_watch` | air | Briseadh idirlín – Tabhair faoi deara nuair atá an t-idirlíon imithe (molta) (2.5.1) |
| `net_check_minutes` | 1 | Briseadh idirlín – Seiceáil gach … nóiméad an bhfuil an t-idirlíon ann (1–60, molta 1) (2.5.1) |
| `net_compare` | air | Briseadh idirlín – Cuir i gcomparáid le Steam ina dhiaidh sin (molta) (2.5.1) |
| `net_compare_minutes` | 120 | Briseadh idirlín – Tabhair an líon seo nóiméad do Steam le tuairisciú (30–720, molta 120) (2.5.1) |
| `net_catch_up` | air | Briseadh idirlín – Déan suas am imeartha agus éachtaí atá ar iarraidh (molta) (2.5.1) |
| `net_min_minutes` | 2 | Briseadh idirlín – Ná tuairiscigh ach briseadh ón líon seo nóiméad (0–120, molta 2) (2.5.1) |
| `net_note_back` | air | Briseadh idirlín – Inis dom nuair atá an t-idirlíon ar ais (molta) (2.5.1) |
| `net_note_result` | air | Briseadh idirlín – Inis dom cad a fuair an chomparáid amach (molta) (2.5.1) |
| `net_board` | air | Briseadh idirlín – Taispeáin an toradh uair amháin mar chlár san aip fóin (molta) (2.5.1) |
| `net_desktop` | air | Briseadh idirlín – Teachtaireacht ar an ríomhaire seo (2.5.1) |
| `net_phone` | air | Briseadh idirlín – Teachtaireacht ar an bhfón (2.5.1) |
| `net_keep` | air | Briseadh idirlín – Coinnigh stair na mbriseadh idirlín. Scríobhtar gach briseadh i mbunachar sonraí taisce an ríomhaire seo lena thús, a dheireadh agus a fhad, agus leis an méid a fuair an chomparáid le Steam amach. Taispeánann an ríomhaire agus an fón é faoi “Idirlíon agus seoltaí IP”. (2.8.5) |
| `net_keep_days` | 365 | Briseadh idirlín – Coinnigh briseadh ar feadh (laethanta). 0 = go deo. Coinnítear an 5,000 briseadh is nuaí ar a mhéad. (2.8.5) |
| `net_keep_short` | air | Briseadh idirlín – Scríobh síos briseadh gearr gan teachtaireacht freisin (2.8.5) |
| `net_public_ip` | air | Briseadh idirlín – Cuardaigh an seoladh ar an idirlíon. Fiafraíonn sé de Cloudflare cén seoladh as a dtagann an ríomhaire seo, agus ach fad atá duine éigin ag féachaint ar an bhforbhreathnú ar an ríomhaire nó ar an bhfón. Ní sheoltar aon rud eile. (2.8.5) |

## Leabharlann
| Eochair | Réamhshocrú | Brí |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | air | cad a chomhairtear mar leabharlann |
| `include_demos` | múchta | Taispeántais. Múchta: ní fhaigheann aon taispeántas am imeartha, is cuma conas a thosófaí é. Is é Steam féin a deir cad is taispeántas ann, ní an t-ainm. (4.0.6) |
| `include_unclear` | múchta | Teidil nach n-aithníonn Steam. Ní deir Steam an taispeántais iad seo. Fad is atá sé seo múchta, ní fhaigheann siad am imeartha. (4.0.6) |
| `extra_appids` | folamh | AppIDanna curtha leis de láimh |
| `excluded` | cluichí frith-chaimiléireachta | gan tosú riamh |
| `hidden_games` | `[]` | Cluichí folaithe (AppIDanna) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Folaigh in: `library` = Am imeartha agus éachtaí, `tools` = Staitisticí, tuairiscí agus uirlisí, `files` = Sábhálacha, seatanna scáileáin agus an Cheardlann, `phone` = Aipeanna fóin, guth agus AI (3.2.2) |
| `hide_running` | múchta | Taispeáin cluiche folaithe fad atá sé ag rith (3.2.2) |
| `hide_alone` | múchta | Ná hidláil cluichí folaithe agus ná díghlasáil a n-éachtaí (3.2.2) |
| `hide_sums` | air | Comhair cluichí folaithe in iomláin agus i ndul chun cinn (3.2.2) |
| `hide_note` | air | Taispeáin faoin liosta cé mhéad cluiche atá folaithe (3.2.2) |
| `auto_refresh_minutes` | 3 | athlódáil an leabharlann le linn ritha, 0 = múchta |
| `watch_for_new_games` | air | fuireachas in ionad críochnú |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | air / air / air | Pictiúir chluiche – Taispeáin pictiúir i liosta na leabharlainne / Cuardaigh pictiúr cluichí níos nuaí ag Steam / Líon na bearnaí ó SteamGridDB (1.6.8) |
| `sgdb_key` | folamh | Eochair SteamGridDB. Saor in aisce: logáil isteach ansin le Steam agus cóipeáil an eochair ó leathanach an API. Stóráiltear criptithe í. |
| `pic_sgdb_style` | `any` | Stíl phictiúir SteamGridDB: `any` = An rátáil is fearr, stíl ar bith, `alternate` = Ealaín eile, `blurred` = Cúlra doiléir, `white_logo` = Lógó bán, `material` = Cothrom agus simplí, `no_logo` = Gan lógó |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | múchta / múchta | Ceadaigh pictiúir ghrinn / Ceadaigh pictiúir atá marcáilte do dhaoine fásta |
| `pic_retry_days` | 14 | Cuardaigh pictiúir atá ar iarraidh arís tar éis (laethanta), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | air / air / 256 | Python: Léigh gach pictiúr sábháilte isteach sa chuimhne tar éis an tosaithe (molta) / Faigh pictiúir atá ar iarraidh don leabharlann iomlán ó Steam go ciúin (molta) / Cuimhne do phictiúir (MB, 256 molta), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | air | Taispeáin pictiúir i gcuardach an tsiopa agus i bPacáistí saor in aisce freisin (1.7.4) |
| `spic_on` / `spic_paused` | múchta / múchta | Pictiúir shiopa iomlán Steam / Curtha ar sos agatsa (1.7.4) |
| `spic_scope` | `store` | Cé na pictiúir: `store` = An siopa iomlán (leabharlann agus liosta mianta ar dtús), `library` = Mo leabharlann amháin, `wishlist` = Mo liosta mianta amháin (1.7.4) |
| `spic_size` | `normal` | Méid an phictiúir: `small` = Beag, 231 x 87 (thart ar 12 KB an ceann), `normal` = Gnáth, 460 x 215 (thart ar 42 KB an ceann, molta), `large` = Mór, 920 x 430 (thart ar 95 KB an ceann) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | air / air / air / air / air / air | Pictiúir de chluichí / Pictiúir de DLCanna / Pictiúir de thaispeántais / Pictiúir de bhogearraí / Gach rud eile (fuaimrianta, físeáin, modanna, crua-earraí) / Cad nach bhfuil eisithe fós freisin (1.7.4) |
| `spic_min_reviews` | 0 | Cluichí leis an líon seo léirmheasanna ar a laghad amháin (0 = gach ceann) (1.7.4) |
| `spic_folder` | "" | Cá gcoinnítear na pictiúir seo (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Spás do na pictiúir seo ar a mhéad (GB, 0 = gan teorainn) / Fág an méid seo saor ar an tiomántán i gcónaí (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Pictiúir ag an am céanna (6 molta) / Pictiúir sa soicind ar a mhéad (20 molta, spárálann sé freastalaithe Steam) / Teorainn luais (Mbit/s, 0 = dada) (1.7.4) |
| `spic_when` | `always` | Cathain a lódálfar: `always` = I gcónaí, sa chúlra (molta), `idle` = Ach nuair nach ndéanann an aip aon rud eile, `window` = Ag uaireanta áirithe amháin (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Ó (uair, 0–23) / Go dtí (uair, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | air / 90 | Ar sos fad atá mé ag imirt (molta) / Lorg pictiúir athraithe tar éis (laethanta, 0 = riamh) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | air / air / air / air / air | Teaghlach Steam (cluichí ar iasacht) (1.6.9) – Léigh teaghlach Steam / Teaghlach (ar iasacht) / Liostaigh cluichí is féidir a fháil ar iasacht nár imir mé riamh freisin / Taispeáin an colún “Úinéir” sa leabharlann / Léigh cé a d’imir cén cluiche agus cathain |
| `family_idle` / `family_achievements` | múchta / múchta | Idláil cluichí ar iasacht (am imeartha) / Díghlasáil éachtaí i gcluichí ar iasacht |
| `family_quiet_days` | 14 | Fág cluiche leis féin má d’imir daoine eile é sna … lá deireanach (0 = múchta) [0–365] |
| `family_min_copies` | 1 | Cluichí atá ag an teaghlach … uair ar a laghad amháin [1–6] |
| `family_max_parallel` | 0 | Cluichí ar iasacht ag an am céanna (0 = gan teorainn bhreise) [0–32] |
| `family_guard_own_days` | 0 | Fág mo chluichí comhroinnte féin leo féin freisin má d’imir daoine eile iad sna … lá deireanach (0 = múchta) [0–365] |
| `family_skip_members` | folamh | Ná hidláil cluichí na ndaoine seo riamh (Ainmneacha nó SteamID64, scartha le camóga) |
| `family_refresh_hours` | 24 | Ceistigh Steam arís tar éis … uair [1–720] |

## Am imeartha
| Eochair | Réamhshocrú | Brí |
|---|---|---|
| `skip_above_hours` | 100 | sprioc-am imeartha, 0 = gan sprioc |
| `hours_per_game` | 12 | uasteorainn in aghaidh an ritha, 0 = gan teorainn |
| `max_parallel` | 30 | cluichí ag an am céanna (1–32) |
| `slot_share` | múchta | Úsáid áiteanna éachtaí saora don am imeartha |
| `slot_share_total` | 32 | Áiteanna don dá mhód le chéile (1–32) |
| `slot_share_pick` | `most_left` | Cén cluiche a dhéanann spás: `most_left` = Is faide óna sprioc / `least_left` = Is gaire dá sprioc / `newest` = An ceann a tosaíodh go deireanach / `longest_run` = Is faide ag rith |
| `slot_share_same_game` | air | Má tá an cluiche atá ag fanacht á idláil é féin, úsáideann sé a áit féin |
| `playlist_active` | `""` | Cad a ritheann (2.0.8): `""` = Leabharlann iomlán / `@paid` = Cluichí íoctha amháin / `@free` = Cluichí saor in aisce amháin / `@free_first` = Cluichí saor in aisce ar dtús, ansin cluichí íoctha / `@paid_first` = Cluichí íoctha ar dtús, ansin cluichí saor in aisce / `@touch` = Imir gach cluiche ar feadh cúpla nóiméad (3.0.3) / `id` = Seinmliostaí |
| `playlists` | `[]` | Seinmliostaí: `name`, `games` (≤ 32), `goal` = `endless` (go dtí go stopfaidh tú é) / `total` (go dtí go bhfuil X u ag gach cluiche) / `each` (X u in aghaidh an chluiche, ansin stop) / `app` (sprioc ó na socruithe), `hours`, `parallel` (Cluichí ag an am céanna (0 = uathoibríoch)), `order` = `list` (mar atá sa liosta seo) / `app` (mar a roghnaíodh os cionn na leabharlainne), `excluded` (Rith cluichí ón liosta eisiachta freisin) |
| `playlist_paid` | `goal: app` | Cluichí íoctha amháin: `goal`, `hours`, `parallel`, `unsold` (Cluichí nach ndíolann Steam a thuilleadh freisin (praghas anaithnid)) |
| `playlist_split` | `goal: app` | Cluichí saor in aisce ar dtús, ansin cluichí íoctha / Cluichí íoctha ar dtús, ansin cluichí saor in aisce / Cluichí saor in aisce amháin: `goal`, `hours`, `parallel`, `fill` (Lig don tábla íochtarach áiteanna a úsáid a fhágann an ceann uachtarach folamh), `unknown` (Cluichí gan phraghas), `family` (Cluichí ar iasacht ón teaghlach) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Imir gach cluiche ar feadh cúpla nóiméad: Nóiméid in aghaidh an chluiche, 1–600 (3.0.3) |
| `touch_games` | `all` | Cé na cluichí: `all` = Gach cluiche le chéile / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Nóiméid bhreise, 0–30. Comhaireann Steam nóiméid iomlána agus beagán déanach. Le cúlchiste beag is cinnte go sroichtear an sprioc. (3.0.3) |
| `touch_parallel` | `0` | Imir gach cluiche ar feadh cúpla nóiméad: Cluichí ag an am céanna (0 = uathoibríoch), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Nuair a shábhálann tú agus cluichí ag rith: `all` = Stop gach cluiche, ansin tosaigh arís / `needed` = Atosaigh ach na cluichí a n-athraíonn a n-am. Do na socruithe a bhfuil cnaipe Sábháil acu. Comhairtear an t-am a rith na cluichí sa dá chás. (3.1.6) |
| `plan_active` | `""` | Cén plean a ritheann: `id` (3.1.7) |
| `plans` | `[]` | Déantar plean de bhloic a ritheann i ndiaidh a chéile. Deir gach bloc cé na cluichí, cá fhad agus cén t-ord. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | An chéad liosta in amharc: `all` = Iad uile / `open` = Oscailte / `done` = Déanta / `skipped` = Scipeáilte (3.0.3) |
| `list_start_when` | `switch` | Cathain a roghnaítear é: `switch` = Gach uair a athraíonn tú go hamharc / `start` = Ag tosú an chláir amháin, ansin cuimhníonn gach amharc ar a liosta (3.0.3) |
| `list_start_playtime` | `""` | An chéad liosta in amharc – Am imeartha: `""` = Mar an gcéanna le gach amharc (3.0.3) |
| `list_start_achievements` | `""` | An chéad liosta in amharc – Éachtaí: `""` = Mar an gcéanna le gach amharc / `checked` = Seiceáilte (3.0.3) |
| `list_start_free` | `""` | An chéad liosta in amharc – Pacáistí saor in aisce: `""` = Mar an gcéanna le gach amharc (3.0.3) |
| `slot_share_resume` | `first` | Leanann cluichí ar sos: `first` = ar dtús, roimh gach ceann eile / `queue` = sa ghnáthord |
| `slot_share_batch` | 1 | Déan spás a luaithe atá an líon seo cluichí ag fanacht |
| `slot_share_wait_minutes` | 60 | … nó tar éis an líon seo nóiméad fanachta (0 = riamh) |
| `slot_share_keep_minutes` | 5 | Ná cuir cluichí a chríochnaíonn laistigh de (nóiméid) ar sos |
| `slot_share_min_run_minutes` | 0 | Lig do gach cluiche rith ar feadh (nóiméid) ar a laghad |
| `slot_share_return_seconds` | 30 | Tabhair an áit ar ais tar éis (soicindí) |
| `slot_share_slow_minutes` | 30 | Comhairtear díghlasáil mar cheann mall ó (nóiméid in aghaidh an chluiche) |
| `slot_share_slow_max` | 0 | Díghlasálacha malla ag an am céanna (0 = gan teorainn bhreise) |
| `playtime_order` | `least_left` | ord |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / folamh | sprioc an phraghais in aghaidh na huaire |
| `paid_on` | múchta | Praghsanna íoctha – Léigh an stair cheannaigh leis féin (3.3.0) |
| `paid_days` | 1 | Praghsanna íoctha – Léigh arís tar éis laethanta [1–30] (3.3.0) |
| `paid_else` | `regular` | Praghsanna íoctha – Cluichí gan cheannach ar eolas: `regular` = Úsáid gnáthphraghas Steam / `current` = Úsáid praghas Steam an lae inniu / `none` = Fág ar lár iad (3.3.0) |
| `paid_split` | `price` | Praghsanna íoctha – Roinnt cluichí in aon cheannach amháin: `price` = Roinn de réir gnáthphraghsanna / `even` = Roinn go cothrom (3.3.0) |
| `paid_dlc` | múchta | Praghsanna íoctha – Cuir DLCanna agus fuaimrianta le praghas a gcluiche (3.3.0) |
| `paid_gifts` | air | Praghsanna íoctha – Comhair bronntanais do dhaoine eile mar airgead caite (3.3.0) |
| `paid_ingame` | air | Praghsanna íoctha – Comhair ceannacháin laistigh de chluichí mar airgead caite (3.3.0) |
| `paid_guard` | air | Praghsanna íoctha – Comhairtear cosaint aisíocaíochta ó fhíorlá an cheannaigh (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Praghsanna íoctha – Inis dom faoi: `deadline` = Críochnaíonn an tréimhse aisíocaíochta go luath / `cheaper` = D’éirigh cluiche is féidir liom a chur ar ais fós níos saoire (3.3.0) |
| `paid_tell_days` | 2 | Praghsanna íoctha – Inis dom laethanta roimh an spriocdháta [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Praghsanna íoctha – Inis dom ón líon seo faoin gcéad níos saoire [1–90] (3.3.0) |
| `paid_desktop` | air | Praghsanna íoctha – Teachtaireacht ar an ríomhaire seo (3.3.0) |
| `paid_phone` | air | Praghsanna íoctha – Teachtaireacht ar an bhfón (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | am críochnaithe mar sprioc (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | rochtain IGDB, colún sa leabharlann, laethanta go dtí go bhfiafraítear de IGDB arís (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | air / 14 / 2.0 | cosaint aisíocaíochta |
| `licence_check` / `licence_retry_days` | air / 7 | Fág cluichí gan cheadúnas ar lár / Fiafraigh de Steam arís tar éis (laethanta) [1–365] (1.7.5) |
| `dlc_check` | air | Fág éachtaí DLCanna nach bhfuil ar an gcuntas ar lár (2.4.5) |
| `dlc_archived` | air | Fág éachtaí cartlannaithe ar lár freisin (2.4.5) |
| `dlc_button` | air | Taispeáin “DLCanna ar iarraidh” os cionn an liosta (2.4.5) |
| `dlc_prices` | air | Cuardaigh cé mhéad atá ar na DLCanna atá ar iarraidh (2.4.5) |
| `dlc_retry_days` | 7 | Seiceáil a leithéid de chluichí arís tar éis (laethanta) (2.4.5) |
| `dlc_click_minutes` | 10 | Seiceáil arís tar éis DLC a oscailt in Steam (nóiméid) (2.4.5) |
| `dlc_price_hours` | 24 | Coinnigh praghsanna DLCanna atá ar iarraidh ar feadh (uaireanta) (2.4.5) |
| `achs_on` | air | Leathanach “Tacair” i bhfuinneog na n-éachtaí (2.5.9) |
| `achs_run` | air | Cloíonn an rith uathoibríoch leis na spriocanna (2.5.9) |
| `achs_goal` | 100 | Sprioc in aghaidh an tacair (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Sprioc in aghaidh an tacair DLC (%) (2.5.9) |
| `achs_pick` | common | Cé na cinn a thagann ar dtús faoi bhun 100%: `common` = Is coitianta ar dtús (molta), `rare` = Is annaimhe ar dtús, `order` = In ord an chluiche, `random` = Randamach (2.5.9) |
| `achs_sort` | steam | Ord na dtacar: `steam` = Mar atá ar Steam, `name` = De réir ainm, `least` = An dul chun cinn is lú ar dtús, `most` = An dul chun cinn is mó ar dtús, `size` = An tacar is mó ar dtús (2.5.9) |
| `achs_show` | gach ceann | Tacair a thaispeántar ar dtús: `all` = Gach tacar, `open` = Fós le déanamh, `done` = Ag a sprioc, `closed` = As raon (2.5.9) |
| `achs_single` | air | Do chluichí a bhfuil tacar amháin acu freisin (2.5.9) |
| `achs_column` | air | Colún “Tacar” ar liosta na n-éachtaí (2.5.9) |
| `achs_english` | múchta | Ainmneacha na dtacar i mBéarla (2.5.9) |
| `pause_when_playing` / `pause_ignore` | air / folamh | sos fad a imríonn tú |
| `limit_watch` | air | Inis dom nuair a thosaím cluiche mé féin agus gach áit Steam tógtha (1.9.9) |
| `limit_watch_action` | `room` | Cad a tharlaíonn ansin: `tell` = Abair liom é, sin uile / `room` = Inis dom, agus déanann cluiche idlála slí |
| `limit_watch_pick` | `most_left` | Cén cluiche a dhéanann spás: `most_left` = Is faide óna sprioc / `least_left` = Is gaire dá sprioc / `newest` = An ceann a tosaíodh go deireanach / `longest_run` = Is faide ag rith |
| `limit_watch_total` | 32 | Meastar lán é os cionn an líon seo cluichí (1–32) |
| `limit_watch_seconds` | 5 | Seiceáil gach (soicind) |
| `limit_watch_after_seconds` | 0 | Ach nuair atá mo chluiche ag rith le (soicindí) |
| `limit_watch_repeat_minutes` | 0 | Cuir i gcuimhne dom gach (nóiméad, 0 = uair amháin in aghaidh an chluiche) |
| `limit_watch_desktop` | air | Fógra ar an ríomhaire seo |
| `limit_watch_phone` | air | Teachtaireacht san aip fóin |
| `limit_watch_room_default` | air | Tá an t-aistriú aonuaire go `room` (2.1.7) déanta |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | air / `pause` (`notify`) / `playtime, achievements, cards` | Ag imirt ar ghléas eile |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Soicindí idir dhá sheiceáil / Nóiméid le fanacht tar éis don chluiche críochnú / Lean ar aghaidh tar éis an líon seo nóiméad gan freagra (0 = lean ag fanacht) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | air / air / múchta / folamh | Fiafraigh de mo ghléasanna Steam atá logáilte isteach (logáil isteach Steam) / Fiafraigh de phróifíl Steam (eochair Web API) / Comhair cluichí nach de chuid Steam iad freisin (liosta na ngléasanna amháin) / Gléasanna nach gcomhairtear |
| `rank_card` | air | Taispeáin an sealgaire rangúcháin ar an leathanach staitisticí (1.9.5) |
| `rank_cards_first` | air | Taispeáin na cártaí uimhreacha os cionn an tsealgaire rangúcháin (3.0.1) |
| `rank_view` | `all` | Comhaireamh síos agus spriocanna do: `all` = Gach rud / `paid` = Cluichí íoctha amháin / `known` = Comhaireann Steam (2.4.9) |
| `rank_table` | air | Taispeáin an tábla “gach rud / cluichí íoctha amháin” (2.4.9) |
| `rank_goal_mode` | `list` | Spriocanna: `list` = ó liosta / `step` = gach cúpla uair an chloig |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Liosta na spriocanna. Scartha le leathstadanna, tá 50k ceart go leor. Déanann ainm iomaitheoir di: Friend = 40k. Comhairtear iomaitheoirí sa dá mhód. |
| `rank_step_hours` | 2000 | Sprioc gach … uair |
| `rank_step_rows` | 5 | Cé mhéad acu le taispeáint |
| `rank_far_goal` | 100000 | Dara sprioc lena thaobh, in uaireanta (0–100000000). Sprioc i bhfad uait lena comhaireamh síos féin, in aice le ceann na chéad chéime eile. Múchann 0 í; a luaithe a shroichtear í imíonn sí. |
| `rank_stripes` | `rows` | Scáthaigh liosta na n-áiteanna agus na spriocanna: `rows` = gach dara ró / `columns` = gach dara colún / `both` = rónna agus colúin / `off` = ar chor ar bith (3.0.1) |
| `rank_clock` | `seconds` | Comhaireamh síos: `seconds` = go dtí an soicind / `minutes` = go dtí an nóiméad / `days` = i laethanta |
| `rank_titles` | air | Taispeáin mo theideal rangúcháin |
| `rank_decimals` | 3 | Deachúlacha an ama imeartha iomláin (0–20). Don uimhir mhór ar an leathanach staitisticí agus san aip fóin; fanann cártaí beaga gearr. Ní chomhaireann Steam féin ach nóiméid, comhaireann an clár gach rud níos mine beo. Críochnaíonn a chlog ag nanashoicindí: níl i ps, fs agus as faoina bhun sin ach seó. |
| `rank_split` | air | Ó 4 dheachúil ar aghaidh, roinn ina uaireanta, nóiméid, soicindí, milleasoicindí agus mar sin de |
| `rank_live_rate` | 10 | Nuashonruithe in aghaidh an tsoicind agus é roinnte (1–30) |
| `rank_days` | `total` | Tiontaigh an t-am imeartha iomlán go laethanta faoina bhun: `total` = Laethanta le deachúil (730.4 lá) / `split` = Laethanta, uaireanta, nóiméid agus soicindí / `off` = Múchta |
| `rank_pace` | `auto` | Luas: `auto` = uathoibríoch / `measured` = tomhaiste ag an aip / `two_weeks` = dhá sheachtain dheireanacha Steam / `plan` = an cás is fearr (gach sliotán ó oíche go maidin) |
| `rank_window_days` | 7 | Tomhais thar na … lá deireanacha |
| `rank_min_hours` | 12 | Cuir muinín sa tomhas tar éis … uair |
| `rank_history_days` | 0 | Coinnigh an stair thomhaiste ar feadh … lá. 0 = go deo. Uimhir amháin san uair atá sa stair, níos déanaí ceann sa lá. |
| `rank_count_free` | air | Comhair cluichí saor in aisce |
| `rank_count_apps` | air | Comhair cláir |
| `rank_count_tools` | air | Comhair uirlisí (4.0.6) |
| `rank_count_family` | múchta | Comhair cluichí teaghlaigh ar iasacht |
| `rank_paid_unsold` | múchta | Comhair cluichí nach ndíoltar a thuilleadh mar chinn íoctha (2.4.9) |
| `rank_ladder` | múchta | Fiafraigh de Steam Ladder faoi m’áit. Seolann sé do Steam ID agus d’eochair chuig steamladder.com, agus dada eile. Oibríonn gach rud thuas gan é. (2.1.2) |
| `ladder_key` | `""` | Eochair Steam Ladder. Tagann sé ó do chuntas ar steamladder.com. Stóráiltear criptithe é. |
| `rank_ladder_area` | `country` | Taispeáin iomaitheoirí ó: `country` = mo thír / `region` = mo réigiún (3.0.0) / `world` = an domhan uile |
| `rank_ladder_minutes` | 10 | Lódáil na huimhreacha ó Steam Ladder arís gach … nóiméad. 0 = leis an gcnaipe amháin. (3.0.0) |
| `rank_ladder_rows` | 5 | Cé mhéad iomaitheoir le taispeáint |
| `rank_ladder_patron` | múchta | Tacaím le Steam Ladder ar Patreon. Nuashonraíonn Steam Ladder do phróifíl leis féin gach uair an chloig ansin. Ní chuireann an aip tús leis sin a thuilleadh, ní dhéanann sí ach na huimhreacha a lódáil. (4.0.7) |
| `rank_ladder_refresh` | air | Iarr ar Steam Ladder mo phróifíl a léamh arís roimh fhiafraí. Gan é seo, d’fhéadfadh d’áit a bheith bunaithe ar sheanuaireanta. Gach 4 huaire ar a mhéad. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Iarr go léifí m’uaireanta arís gach … uair. Ag amanna seasta, comhairthe ó mheán oíche. 4 = ag 0, 4, 8, 12, 16 agus 20 a chlog. Má dhiúltaíonn Steam Ladder, baineann an aip triail eile as gach nóiméad. (3.0.0) |
| `rank_places` | air | Taispeáin na chéad áiteanna eile, i bhfad faoi bhun an 100 is fearr freisin (2.9.2) |
| `rank_place_rows` | 5 | Cé mhéad áit eile le taispeáint (2.9.2) |
| `rank_place_step` | 0 | Céimeanna idir na háiteanna. 1 = gach áit ar leith. 0 = uathoibríoch: uimhreacha cruinne a oireann do d’áit. (2.9.2) |
| `rank_place_since` | `day` | Cuir m’áit i gcomparáid le: `day` = an lá roimhe, `week` = seachtain ó shin, `month` = mí ó shin, `start` = an chéad fhéachaint riamh (2.9.2) |
| `party_on` | air | Ceiliúir nuair a shroicheann an t-am imeartha iomlán sprioc (3.0.7) |
| `party_goals` | `20000` | Spriocanna le ceiliúradh. Scar iad le ; agus tabhair ainm orthu más mian leat: 20k; Leath bealaigh = 50000 (3.0.7) |
| `party_source` | `own` | Ceiliúir: `own` = na spriocanna seo amháin / `countdown` = spriocanna an chomhairimh síos / `both` = an dá cheann (3.0.7) |
| `party_view` | `all` | An t-iomlán a chomhairtear: `all` = Gach rud / `paid` = Cluichí íoctha amháin / `known` = Comhaireann Steam (3.0.7) |
| `party_late_days` | 7 | Déan cóisir a cailleadh suas le … lá níos déanaí. Le haghaidh spriocanna a sáraíodh sula raibh an aip in ann iad a cheiliúradh. 0 = riamh. (3.0.7) |
| `party_show` | `note` | Ar an ríomhaire: `note` = nóta beag le cnaipe / `open` = an pictiúr láithreach, má tá an fhuinneog chun tosaigh / `off` = dada, ach líne sna staitisticí (3.0.7) |
| `party_animate` | air | Lig do bheagán coinfití titim (3.0.7) |
| `party_wait_play` | air | Fan fad atá mé ag imirt (3.0.7) |
| `party_quiet` | air | Fan le linn na n-uaireanta ciúine (3.0.7) |
| `party_quiet_from` | 22 | Ciúin ó (uair) (3.0.7) |
| `party_quiet_to` | 8 | Ciúin go dtí (uair) (3.0.7) |
| `party_phone` | air | Inis don aip fóin freisin (3.0.7) |
| `party_humor` | air | Abairt thirim amháin faoi bhun na huimhreach (3.0.7) |
| `party_pic_form` | `wide` | Formáid: `wide` = leathan (1920 × 1080) / `square` = cearnach (1080 × 1080) / `story` = ingearach (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Dathanna: `auto` = cosúil leis an bhfuinneog / `dark` = dorcha / `light` = geal (3.0.7) |
| `party_pic_name` | – | Ainm ar an bpictiúr. Fág folamh é le haghaidh pictiúr gan ainm. (3.0.7) |
| `party_pic_date` | air | Dáta ar an bpictiúr (3.0.7) |
| `party_pic_days` | air | Laethanta gan sos ar an bpictiúr (3.0.7) |
| `party_pic_games` | air | Líon na gcluichí ar an bpictiúr (3.0.7) |

## Éachtaí
| Eochair | Réamhshocrú | Brí |
|---|---|---|
| `achievements_max_parallel` | 1 | cluichí ag an am céanna |
| `achievements_max` | 0 | uasmhéid in aghaidh an chluiche, 0 = gach ceann |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | sos idir éachtaí |
| `achievements_natural` | múchta | cinn choitianta ar dtús |
| `ach_pace_mode` | `manual` | Ord agus sosanna: `manual` = De láimh (sos féin i soicindí) / `global` = Ó na rátaí díghlasála domhanda / `friend` = Cosúil le próifíl phoiblí carad |
| `ach_pace_basis` | `game` | Socraítear an t-am mar `game` = uaireanta in aghaidh an chluiche / `achievement` = meánnóiméid in aghaidh an éachta |
| `ach_pace_hours` | 10 | Uaireanta do gach éacht i gcluiche |
| `ach_pace_minutes` | 15 | Nóiméid in aghaidh an éachta (meán) |
| `ach_pace_even_share` | 25 | Sciar den am spréite go cothrom (%) |
| `ach_pace_jitter` | 30 | Athrú randamach ar gach sos (± %) |
| `ach_pace_min_gap_seconds` | 20 | An sos is giorra (soicindí) |
| `ach_pace_max_gap_minutes` | 180 | An sos is faide (nóiméid, 0 = gan teorainn) |
| `ach_pace_first_delay_minutes` | 5 | Fan roimh an gcéad éacht (nóiméid) |
| `ach_pace_friend` | – | Cara (SteamID64, nasc próifíle nó ainm saincheaptha) |
| `ach_pace_friend_speed` | 1 | Luas (2 = dhá uair chomh tapa leis an gcara) |
| `ach_pace_missing` | `global` | Éachtaí nach bhfuil ag an gcara: `global` = díghlasáil ina dhiaidh sin de réir ráta domhanda / `blend` = díghlasáil eatarthu, san áit a n-oireann an ráta domhanda / `skip` = fág faoi ghlas iad |
| `ach_pace_fallback` | `global` | Nuair nach dtaispeánann an phróifíl aon rud do chluiche: `global` = úsáid na rátaí díghlasála domhanda / `skip` = fág an cluiche ina aonar |
| `ach_pace_more` | – | Tuilleadh próifílí (scartha le camóga) (2.5.4) |
| `ach_pace_pick` | `first` | Le roinnt próifílí: `first` = glac an chéad cheann a oireann / `most` = glac an ceann leis an líon is mó éachtaí (2.5.4) |
| `ach_pace_take` | `both` | Glac ón bpróifíl: `both` = ord agus sosanna / `order` = an t-ord amháin (2.5.4) |
| `ach_pace_stretch` | `speed` | Fad cluiche: `speed` = mar atá sa phróifíl, athraithe ag an luas / `total` = sín nó crap go dtí an t-am atá socraithe thíos (2.5.4) |
| `ach_pace_min_cover` | 20 | Éachtaí le ham díghlasála a chaithfidh a bheith ag an bpróifíl (%, 0 = is cuma) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Scipeáil próifíl má tháinig níos mó ag nóiméad amháin (%, 100 = riamh) (2.5.4) |
| `ach_pace_keep_days` | 30 | Coinnigh teimpléid (laethanta, 0 = fiafraigh de Steam gach uair) (2.5.4) |
| `ach_pace_night` | múchta | Ná díghlasáil aon rud san oíche (2.5.4) |
| `ach_pace_night_from` | 23 | Ciúin ó (uair) (2.5.4) |
| `ach_pace_night_to` | 7 | Ciúin go dtí (uair) (2.5.4) |
| `ach_pace_night_spread` | 45 | Lean ar aghaidh go randamach suas le … nóiméad tar éis na hoíche (2.5.4) |
| `ach_pace_games` | – | Próifíl féin don chluiche seo (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | 100% is tapúla: ord (`effort`, `rarest`, `open`, `progress`, `hours`), an líon is mó éachtaí oscailte, an ráta is ísle, an dul chun cinn is ísle, cé na cluichí a fhágtar ar lár, meáchan na gcinn annamh |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Cá fhad a fhanann rátaí domhanda úr, cluichí a léitear ag an am céanna, sos idir dhá iarratas |
| `ach_guide_*` | `steam` | Cuardach treoracha: suíomh (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), seoladh féin, focail bhreise, frása cruinn, ord ar Steam |
| `ach_chart_*` | 90, `day`, `auto` | Cairt: tréimhse i laethanta (0 = gach rud), barra in aghaidh `day`/`week`/`month`/`year`, foinse, scála logartamach, suim reatha |
| `ach_count_library` | air | comhair gach éacht sa leabharlann |
| `ach_count_steam` | air | comhair mar a dhéanann próifíl Steam (1.0.9) |
| `ach_table_on` | air | Taispeáin an tábla “leabharlann, pacáistí saor in aisce, Steam ar fad” sa chluaisín Éachtaí (2.2.1) |
| `ach_table_games` | air | Colún le líon na gcluichí (2.2.1) |
| `ach_table_have` | air | Colún lena bhfuil agat cheana (2.2.1) |
| `ach_table_gone` | múchta | Comhair cluichí nach ndíoltar a thuilleadh freisin (2.2.1) |
| `ach_table_only_games` | múchta | “Gach cluiche ar Steam”: fíorchluichí amháin, gan taispeántais ná bogearraí (2.2.1) |
| `perfect_on` | `true` | Coinnigh súil ar na cluichí atá ag 100% (3.2.0) |
| `perfect_hours` | `12` | Féach gach (uair an chloig) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Inis dom faoi: `new` Cuireadh éachtaí nua leis / `gone` Athshocraíodh éachtaí / `back` Tá cluiche ag 100 % arís (3.2.0) |
| `perfect_min` | `1` | Tuairiscigh ón líon seo éachtaí nua ar aghaidh (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Nuair a dhíghlasálann an mód éachtaí na cinn nua: `run` An chéad uair eile a ritheann sé / `wait` Tar éis roinnt laethanta amháin / `hand` Nuair a deirimse é amháin (3.2.0) |
| `perfect_wait_days` | `7` | Fan an líon seo laethanta (1–90) (3.2.0) |
| `perfect_family` | `false` | Cluichí ar iasacht ón teaghlach Steam freisin (3.2.0) |
| `perfect_keep_days` | `365` | Coinnigh cluichí atá ag 100% arís sa liosta (laethanta) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Teachtaireacht ar an ríomhaire seo (3.2.0) |
| `perfect_phone` | `true` | Teachtaireacht ar an bhfón (3.2.0) |
| `catalog_cache` | múchta | cuir freagraí do gach aip ar Steam sa taisce, ní do do leabharlann amháin (1.1.9) |
| `cache_dir` | folamh | fillteán féin do gach taisce; folamh = `<data folder>\cache` (1.1.9) |
| `log_dir` | folamh | fillteán féin do na comhaid loga; folamh = fillteán sonraí (1.8.3) |
| `move_compare` | `content` | conas a chuirtear cóip a bogadh i gcomparáid: `content` nó `size` (1.8.3) |
| `move_originals` | `delete` | bunchóipeanna tar éis bogtha: `delete` nó `keep` (1.8.3) |
| `connect_settings` | `old` | cé leis na socruithe a chomhairtear nuair a cheanglaítear seanfhillteán: `old` (an fhillteáin) nó `new` (an ríomhaire seo) (2.1.5) |
| `achievements_order` | `progress` | ord |

## Pacáistí saor in aisce
| Eochair | Réamhshocrú | Brí |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | air/múchta/air/air/múchta/múchta | cineálacha |
| `free_only_achievements` / `free_only_trading_cards` | air / múchta | gnéithe |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | air | seiceálacha roimh éileamh |
| `free_only_wishlist` / `free_only_promos` | múchta | cúngaigh |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | air / air / air / múchta | 🔄 Dialóg athlódála: cad a ghlantar (cuimhnítear ar an rogha dheireanach) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | teorainn ghníomhachtaithe Steam |
| `free_random_checks` | 2 | pacáistí randamacha a shocraíonn tar éis diúltaithe, 0 = go dtí go n-oibríonn ceann |
| `free_request_delay` | 1.5 | soicindí idir iarratais |
| `free_include_playtests` / `free_playtest_request` | múchta / múchta | tástálacha imeartha mar chineál; iarr rochtain ar na cinn dúnta |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / múchta / air | íosrátáil ina %, íoslíon léirmheasanna, coinnigh teidil gan léirmheasanna, úsáid rátáil an bhunchluiche |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / ceann ar bith | IDanna clibeanna Steam atá uait / gan iarraidh; `any` nó `all` díobh |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / ceann ar bith / múchta / air | Uimhreacha teanga Steam; `any` nó `all`, le fuaim iomlán amháin, coinnigh teidil gan sonraí |
| `free_pause_when_playing` / `free_pause_resume_minutes` | air / 0 | cuir an t-éileamh ar sos fad a imríonn tú; nóiméid bhreise tar éis don chluiche dúnadh |
| `free_watch_hours` / `free_watch_claim` | 0 / air | faireoir |
| `free_live` / `free_live_minutes` | air / 5 | léigh liosta athruithe Steam; nóiméid idir dhá fhéachaint (1–1440) |
| `free_live_first` / `free_live_tell` | gach ceann / gach ceann | cad a théann chun tosaigh / cad a thuairiscítear: `all`, `timed` (le dáta deiridh amháin), `off` |
| `free_live_claim` | múchta | cuir aimsithe leis láithreach, fiú nuair nach bhfuil Pacáistí saor in aisce ag rith |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | air / 6 / 30 | cuimhnigh ar phacáistí nach bhfuil amuigh fós; féach orthu arís gach … uair an chloig; déan dearmad ar rud aimsithe tar éis … lá |
| `free_live_catalog` | air | scríobh cluichí athraithe isteach i gcatalóg Steam (teastaíonn `catalog_cache`) |
| `free_dlc` | air | Lorg DLCanna saor in aisce do gach cluiche (2.4.6) |
| `free_dlc_own` | air | Cluichí atá agat cheana freisin (2.4.6) |
| `free_dlc_first` | nua | Chun tosaigh sa chiú: `new` = DLCanna cluichí díreach curtha leis, `all` = Gach DLC saor in aisce, `off` = Dada, coinnigh ord an liosta (2.4.6) |
| `free_dlc_claim` | nua | Cuir leis gan “Tosaigh”: `new` = Díreach tar éis a gcluiche a chur leis, `all` = Iad uile, `off` = Riamh, ach agus Pacáistí saor in aisce ag rith (2.4.6) |
| `free_dlc_always` | air | Fiú nuair atá DLCanna múchta thuas (2.4.6) |
| `free_dlc_steam` | múchta | Oscail DLCanna in Steam nach féidir ach le Steam féin a chur leis (2.4.6) |
| `free_dlc_tell` | air | Abair liom nuair a aimsíodh cinn (2.4.6) |
| `free_dlc_days` | 14 | Féach ar chluiche arís tar éis (laethanta) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Sos idir dhá cheist (ms) (2.4.6) |
| `pipeline_loop` | air | lúb gan deireadh: na chéad phacáistí eile tar éis na tréimhse fuaraithe (baineadh céimeanna eile na píblíne amach in 1.0.5) |

## Uirlisí
| Eochair | Réamhshocrú | Brí |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | cártaí trádála |
| `cards_order` | fewest_drops | Ord: `fewest_drops` an líon cártaí fágtha is lú ar dtús, `most_drops` an líon cártaí fágtha is mó ar dtús, `least_played` na cinn is lú imeartha ar dtús, `most_played` na cinn is mó imeartha ar dtús, `name` de réir ainm, `appid` de réir AppID, `random` randamach (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Téamh suas: rith cluichí atá faoi bhun an oiread seo uaireanta le chéile ar dtús (0 = múchta) / Cluichí ag an am céanna le linn an téimh suas (1.6.1) |
| `cards_mode` | `sweep` | Cártaí trádála – Conas: `sweep` = In aon scuabadh amháin (molta) / `all` = Iad uile ag an am céanna / `own` = Mo chuid uimhreacha féin (3.0.4) |
| `cards_sweep_hours` | 3.0 | Cártaí trádála – Uaireanta a theastaíonn ó chluiche ar dtús (3.0.4) |
| `cards_quick_minutes` | 5 | Cártaí trádála – Lorg cártaí nua gach (nóiméad) (3.0.4) |
| `cards_skip_hours` | 6.0 | Cártaí trádála – Uaireanta gan chárta go dtí go dtéann na cinn eile ar dtús (3.0.4) |
| `cards_hold_others` | air | Cártaí trádála – Cuir Am imeartha agus Éachtaí ar sos idir an dá linn (3.0.4) |
| `cards_tell` | `card` | Cártaí trádála – Teachtaireacht chuig an bhfón: `card` = do gach cárta / `game` = do gach cluiche críochnaithe / `end` = nuair atá gach rud déanta amháin / `off` = riamh (3.0.4) |
| `cw_on` | múchta | Faire cártaí – Lorg cártaí trádála oscailte go huathoibríoch (3.3.1) |
| `cw_hours` | 12 | Faire cártaí – Féach gach (uair an chloig) [1–168] (3.3.1) |
| `cw_do` | `start` | Faire cártaí – Nuair atá cártaí oscailte: `start` = Bailigh iad / `tell` = Abair liom é, sin uile (3.3.1) |
| `cw_which` | `all` | Faire cártaí – Cé na cártaí a chomhairtear: `all` = Gach cárta oscailte / `new` = Cártaí a cuireadh leis ón bhféachaint dheireanach amháin (3.3.1) |
| `cw_only` | múchta | Faire cártaí – Bailigh ó na cluichí a bhfuil cártaí nua acu amháin (3.3.1) |
| `cw_min` | 1 | Faire cártaí – Ná tosaigh ach ón líon seo cártaí oscailte [1–100] (3.3.1) |
| `cw_busy` | `now` | Faire cártaí – Má tá am imeartha nó éachtaí ag rith: `now` = Tosaigh na cártaí mar sin féin / `wait` = Fan go dtí go mbeidh siad críochnaithe (3.3.1) |
| `cw_refund` | air | Faire cártaí – Fág cluichí ar féidir aisíocaíocht a fháil orthu fós leo féin (3.3.1) |
| `cw_desktop` | air | Faire cártaí – Teachtaireacht ar an ríomhaire seo (3.3.1) |
| `cw_phone` | air | Faire cártaí – Teachtaireacht ar an bhfón (3.3.1) |
| `market_sell_enabled` | múchta | Ceadaigh díol (le réamhamharc agus ceist i gcónaí) (1.6.1) |
| `market_strategy` | is ísle | Riail phraghais: `lowest` mar an gcéanna leis an tairiscint is saoire, `undercut` díreach faoi bhun na tairisceana is saoire, `median` airmheán na ndíolachán le déanaí, `higher` an ceann is airde den tairiscint agus den airmheán (1.6.1) |
| `market_undercut` | 1 | Gearr faoi de (ceint) (1.6.1) |
| `market_adjust_percent` | 0 | Ardaigh nó ísligh an praghas (%) (1.6.1) |
| `market_min_price` | 0.05 | An praghas is ísle a íocann an ceannaitheoir (1.6.1) |
| `market_review_above` | 2 | Os cionn an phraghais seo ach ceann amháin ag an am (0 = múchta) (1.6.1) |
| `market_keep_copies` | 1 | Cóipeanna de gach mír a fhanann (1.6.1) |
| `market_keep_foil` | air | Ná díol cártaí scragaill riamh (1.6.1) |
| `market_kinds` | cárta | Roghnaíonn “Mol”: `card` Cárta, `foil` Cárta scragaill, `booster` Paca treisithe, `background` Cúlra, `emoticon` Straoiseog, `gems` Seoda, `other` Eile (1.6.1) |
| `market_exclude` | "" | Ná díol míreanna na gcluichí seo riamh (AppIDanna) (1.6.1) |
| `market_daily_items` | 50 | Píosaí in aghaidh an lae ar a mhéad (0 = gan teorainn) (1.6.1) |
| `market_daily_value` | 0 | Méid in aghaidh an lae ar a mhéad (0 = gan teorainn) (1.6.1) |
| `market_price_pause` | 4 | Sos idir praghsanna (soicindí) (1.6.1) |
| `market_sell_pause` | 10 | Sos idir díolacháin (soicindí) (1.6.1) |
| `market_sell_block` | 0 | Sos níos faide tar éis an líon seo míreanna (0 = riamh) (3.2.5) |
| `market_sell_rest` | 5 | Fad an tsosa sin (nóiméid) (3.2.5) |
| `market_sell_waiting` | 0 | Fan fad atá an líon seo liostuithe gan deimhniú (0 = ná seiceáil) (3.2.5) |
| `market_sell_order` | `list` | Ord an díolacháin: `list` = mar atá sa liosta, `dear` = is daoire ar dtús, `cheap` = is saoire ar dtús, `game` = cluiche ar chluiche (3.2.5) |
| `market_backoff_minutes` | 5 | Fan tar éis “an iomarca iarratas” (nóiméid) (1.6.1) |
| `market_price_hours` | 12 | Úsáid praghas ar feadh (uaireanta) (1.6.1) |
| `market_currency` | 3 | Airgeadra fad atá an sparán anaithnid (1.6.1) |
| `market_destroy_enabled` | múchta | Ceadaigh seoda, suaitheantais agus pacaí treisithe (ní féidir iad a chealú) (1.6.1) |
| `market_orders_with_prices` | múchta | Fiafraíonn “Faigh praghsanna” faoin ordú ceannaigh is airde freisin (1.8.9) |
| `market_order_min_percent` | 70 | Ná díol le hordú ceannaigh ach ón sciar seo den tairiscint is saoire (%, 0 = i gcónaí) (1.8.9) |
| `market_order_levels` | 1 | Cé mhéad céim praghais d’orduithe ceannaigh a úsáidtear (1.8.9) |
| `market_reprice_raise` | air | Is féidir le praghsanna nua a bheith níos airde freisin (1.8.9) |
| `market_reprice_max_drop` | 50 | Ná hísligh praghas riamh níos mó ná (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Ná bac le hathruithe praghais níos lú (ceint) (1.8.9) |
| `market_reprice_min_days` | 0 | Liostuithe atá an líon seo laethanta d’aois ar a laghad amháin (1.8.9) |
| `market_booster_keep` | 0 | Pacaí treisithe de gach cluiche a fhanann dúnta (1.8.9) |
| `market_booster_gems_keep` | 0 | Seoda a choinnítear (1.8.9) |
| `market_booster_untradable` | múchta | Úsáid seoda a dhéanann paca nach bhfuil intrádála freisin (1.8.9) |
| `market_booster_max` | 10 | Uasmhéid pacaí treisithe a dhéantar in aon turas (0 = gan teorainn) (1.8.9) |
| `market_trade_bot` | air | Taispeáin cártaí ar iarraidh ag an mbota trádála (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | gach ceann | Taispeánann an liosta suaitheantas: `all` gach suaitheantas, `some` ach iad siúd le cártaí ag an mbota trádála, `complete` ach má tá gach cárta ar iarraidh ag an mbota trádála (1.9.1) |
| `market_trade_max_missing` | 0 | Leis an scagaire seo: cártaí ar iarraidh ar a mhéad (0 = is cuma) (1.9.1) |
| `market_trade_max_credits` | 0 | Leis an scagaire seo: creidmheasanna in aghaidh an chárta ar a mhéad (0 = is cuma) (1.9.1) |
| `market_trade_auto` | múchta | Fiafraigh den bhota trádála aon uair a lódáiltear na suaitheantais (1.9.1) |
| `market_trade_details` | air | Léann “Cártaí ar iarraidh” leathanach an chluiche sin ag an mbota trádála freisin (1.9.1) |
| `market_trade_hours` | 6 | Úsáid stoc an bhota trádála ar feadh (uaireanta) (1.9.1) |
| `inventory_filter` | {} | Scagaire (1.9.3) |
| `inventory_protect` | [] | Cosain / bain an chosaint (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | Folaíonn “Díol gach rud” (1.9.3) |
| `inventory_keep_copies` | 0 | Cóipeanna de gach mír a fhanann (1.9.3) |
| `inventory_keep_foil` | múchta | Ná díol cártaí scragaill riamh (1.9.3) |
| `inventory_min_price` | 0.03 | An praghas is ísle a íocann an ceannaitheoir (1.9.3) |
| `inventory_review_above` | 2.0 | Os cionn an phraghais seo ach ceann amháin ag an am (0 = múchta) (1.9.3) |
| `inventory_daily_items` | 0 | Píosaí in aghaidh an lae ar a mhéad (0 = gan teorainn) (1.9.3) |
| `inventory_daily_value` | 0.0 | Méid in aghaidh an lae ar a mhéad (0 = gan teorainn) (1.9.3) |
| `inventory_fresh_hours` | 6 | Roimh dhíol, fiafraigh arís faoi phraghsanna níos sine ná (uaireanta) (1.9.3) |
| `inventory_autoload` | air | Lódáil an fardal nuair a osclaítear an leathanach seo (1.9.3) |
| `inventory_autoprice` | múchta | Faigh na praghsanna díreach tar éis lódála (1.9.3) |
| `inventory_skip_games` | "" | Ná lódáil fardail na gcluichí seo (AppIDanna) (1.9.3) |
| `inventory_load_pause` | 3.0 | Sos idir dhá fhardal (soicindí) (1.9.3) |
| `inventory_double` | market | Déchliceáil (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Colúin (1.9.3) |
| `inventory_old_prices` | air | Lean ag taispeáint seanphraghsanna (liath) go dtí go bhfuil cinn nua ann (2.3.8) |
| `inventory_worth` | air | Scríobh síos uair sa lá cad is fiú an fardal (2.3.8) |
| `inventory_history_auto` | múchta | Lódáil an stair phraghais in éineacht leis na praghsanna (ceist amháin eile in aghaidh na míre) (2.3.8) |
| `inventory_update_days` | 1 | Mo mhíreanna (ábhar agus praghsanna) (2.4.4) |
| `inventory_history_hours` | 168 | Iarr stair phraghais arís tar éis (uaireanta) (2.3.8) |
| `inventory_history_days` | 0 | Laethanta staire le coinneáil in aghaidh na míre (0 = gach rud) (2.3.8) |
| `inventory_log_keep` | múchta | Cá fhad é a choinneáil (2.4.0) |
| `inventory_log_own_days` | 60 | Do líon laethanta féin (scriostar iontrálacha níos sine) (2.4.0) |
| `inventory_log_counts` | air | Scríobh síos nuair a athraíonn líon na bpíosaí (2.4.0) |
| `inventory_log_prices` | air | Scríobh síos nuair a athraíonn an praghas (2.4.0) |
| `inventory_log_step` | athrú | Cé chomh géar is a leantar praghsanna (2.4.0) |
| `inventory_log_auto_hours` | 24 | Léigh an fardal leis féin gach … uair (0 = ach nuair a bhrúnn tú Lódáil) (2.4.0) |
| `inventory_log_auto_prices` | múchta | Fiafraigh faoi na praghsanna freisin ansin (ceist amháin in aghaidh na míre) (2.4.0) |
| `inventory_log_items` | {} | Coinnigh an mhír seo (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | aláram margaí |
| `wp_scope` | `all` | Liosta mianta agus aláram margaí – Inis dom faoi: `all` = gach cluiche ar an liosta mianta / `own` = cluichí lena bpraghas mianta féin amháin (3.3.3) |
| `wp_low` | `off` | Liosta mianta agus aláram margaí – Gach cluiche: ag an bpraghas is ísle freisin: `off` = níl / `match` = nuair a shroichtear é / `new` = ach nuair a sháraítear é (3.3.3) |
| `wp_ends` | 0 | Liosta mianta agus aláram margaí – Cuir i gcuimhne dom … uair sula gcríochnaíonn tairiscint (0 = ná cuir) [0–168] (3.3.3) |
| `wp_desktop` | air | Liosta mianta agus aláram margaí – Teachtaireacht ar an ríomhaire seo (3.3.3) |
| `wp_phone` | air | Liosta mianta agus aláram margaí – Teachtaireacht ar an bhfón (3.3.3) |
| `savegame_dir` / `savegame_keep` | fillteán sonraí / 10 | sábhálacha |
| `asv_on` | múchta | Cúltacaigh sábhálacha go huathoibríoch – Cúltacaigh tar éis imeartha (3.3.4) |
| `asv_keep` | 5 | Cúltacaigh sábhálacha go huathoibríoch – Cúltacaí uathoibríocha in aghaidh an chluiche (0 = gach ceann) [0–999] (3.3.4) |
| `asv_scope` | `all` | Cúltacaigh sábhálacha go huathoibríoch – Cé na cluichí: `all` = Gach ceann a imrím / `only` = Iad siúd sa liosta amháin / `except` = Gach ceann seachas iad siúd sa liosta (3.3.4) |
| `asv_games` | `[]` | Cúltacaigh sábhálacha go huathoibríoch – Liosta cluichí (AppIDanna) (3.3.4) |
| `asv_wait` | 20 | Cúltacaigh sábhálacha go huathoibríoch – Soicindí le fanacht tar éis don chluiche críochnú [5–600] (3.3.4) |
| `asv_start` | múchta | Cúltacaigh sábhálacha go huathoibríoch – Cúltacaigh freisin nuair a thosaíonn cluiche (3.3.4) |
| `asv_every` | 0 | Cúltacaigh sábhálacha go huathoibríoch – Le linn imeartha freisin, gach … nóiméad (0 = ná déan) [0–240] (3.3.4) |
| `asv_min` | 0 | Cúltacaigh sábhálacha go huathoibríoch – Ach tar éis … nóiméad imeartha ar a laghad [0–120] (3.3.4) |
| `asv_days` | 0 | Cúltacaigh sábhálacha go huathoibríoch – Scrios cúltacaí uathoibríocha tar éis … lá (0 = riamh) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Cúltacaigh sábhálacha go huathoibríoch – Fág cluichí le sábhálacha os cionn … MB ar lár [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Cúltacaigh sábhálacha go huathoibríoch – Spás do gach cúltaca uathoibríoch le chéile i MB (0 = gan teorainn) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Cúltacaigh sábhálacha go huathoibríoch – Teachtaireachtaí faoi chúltacaí uathoibríocha: `trouble` = Ach nuair a chuaigh rud éigin amú / `all` = Tar éis gach cúltaca / `none` = Riamh (3.3.4) |
| `asv_desktop` | air | Cúltacaigh sábhálacha go huathoibríoch – Teachtaireacht ar an ríomhaire seo (3.3.4) |
| `asv_phone` | air | Cúltacaigh sábhálacha go huathoibríoch – Teachtaireacht ar an bhfón (3.3.4) |
| `lv_on` | múchta | Leibhéal Steam – Féach ar mo leibhéal go rialta (3.3.5) |
| `lv_hours` | 12 | Leibhéal Steam – Féach gach (uair an chloig) [1–168] (3.3.5) |
| `lv_goal` | `next` | Leibhéal Steam – Sprioc: `next` = An chéad leibhéal eile / `ten` = An chéad deich iomlán eile (cás taispeána nua) / `own` = Leibhéal de mo rogha féin (3.3.5) |
| `lv_own` | 100 | Leibhéal Steam – Mo sprioc: leibhéal [1–5000] (3.3.5) |
| `lv_badge` | 5 | Leibhéal Steam – Déan suaitheantais suas go dtí an leibhéal seo [1–5] (3.3.5) |
| `lv_foil` | múchta | Leibhéal Steam – Suaitheantais scragaill freisin (daor) (3.3.5) |
| `lv_skip_drops` | air | Leibhéal Steam – Fág cluichí a thugann cártaí saor in aisce fós ar lár (3.3.5) |
| `lv_step` | 0 | Leibhéal Steam – An méid is mó do leibhéal suaitheantais amháin (0 = gan teorainn) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Leibhéal Steam – An méid is mó san iomlán (0 = gan teorainn) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Leibhéal Steam – Ríomh an líon seo tacar in aon turas [1–200] (3.3.5) |
| `lv_tell` | `up` | Leibhéal Steam – Inis dom: `up` = Ag gach leibhéal nua / `goal` = Ach nuair a shroichtear mo sprioc féin / `none` = Riamh (3.3.5) |
| `lv_desktop` | air | Leibhéal Steam – Teachtaireacht ar an ríomhaire seo (3.3.5) |
| `lv_phone` | air | Leibhéal Steam – Teachtaireacht ar an bhfón (3.3.5) |
| `sc_on` | múchta | Seiceáil Steam – Seiceáil Steam go rialta (3.3.7) |
| `sc_tell` | `changed` | Seiceáil Steam – Inis dom faoi: `changed` = Ach nuair a d’athraigh Steam rud éigin / `all` = Do logáil isteach as feidhm, eochair mhícheart nó fabht freisin / `none` = Riamh (3.3.7) |
| `sc_hours` | 24 | Seiceáil Steam – Féach gach (uair an chloig) [1–336] (3.3.7) |
| `sc_sure` | 2 | Seiceáil Steam – Ná tuairiscigh ach tar éis an líon seo féachaintí as a chéile [1–5] (3.3.7) |
| `sc_well` | air | Seiceáil Steam – Abair nuair a oibríonn sé arís freisin (3.3.7) |
| `sc_pause` | 1 | Seiceáil Steam – Sos idir dhá cheist (soicindí) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Seiceáil Steam – Comhairtear freagra mar cheann mall ó (soicindí, 0 = riamh) [0–60] (3.3.7) |
| `sc_probes` | `all` | Seiceáil Steam – Cad atá le fiafraí de Steam: `price` = Praghsanna sa siopa / `dlcs` = DLCanna cluiche (3.4.9) / `details` = Sonraí cluiche amháin / `page` = Leathanach siopa cluiche / `search` = Cuardach ar chluichí saor in aisce / `tags` = Ainmneacha na gclibeanna / `rare` = Cé chomh hannamh is atá éachtaí / `sets` = Liosta éachtaí lena thacair / `news` = Nuacht cluiche / `players` = Cé mhéad duine atá ag imirt cluiche (3.5.2) / `mods` = Leaganacha modanna Ceardlainne (3.5.9) / `servers` = Liosta fhreastalaithe Steam / `market` = Praghsanna ar an margadh / `library` = Do chluichí agus a n-uaireanta / `counts` = D’éachtaí in aghaidh an chluiche / `trophies` = Cé chomh hannamh is atá d’éachtaí (3.4.3) / `level` = Do leibhéal agus do shuaitheantais / `profile` = Do phróifíl / `wishes` = Do liosta mianta / `friends` = Liosta do chairde / `owned` = Cad is le do chuntas / `licences` = Do cheadúnais / `history` = Do stair cheannaigh / `cloud` = Comhaid i Steam Cloud (3.5.3) / `badges` = Do leathanach suaitheantas le cártaí fágtha / `inventory` = D’fhardal / `wallet` = Airgeadra agus táillí do sparáin / `listings` = Do thairiscintí ar an margadh / `boosters` = Leathanach chun pacaí treisithe a dhéanamh / `family` = Do theaghlach Steam / `devices` = Gléasanna logáilte isteach i Steam (3.3.7) |
| `sc_desktop` | air | Seiceáil Steam – Teachtaireacht ar an ríomhaire seo (3.3.7) |
| `sc_phone` | air | Seiceáil Steam – Teachtaireacht ar an bhfón (3.3.7) |
| `ssg_on` | múchta | Cóipeáil seatanna scáileáin go huathoibríoch – Cóipeáil seatanna scáileáin nua leis féin (3.3.8) |
| `ssg_dir` | `""` | Cóipeáil seatanna scáileáin go huathoibríoch – Fillteán do na cóipeanna. Folamh = “Steam-Screenshots” i do phictiúir. Má roghnaíonn tú fillteán a choinníonn do néal i gcomhthráth, mar shampla Proton Drive nó OneDrive, téann na pictiúir ansin leo féin. (3.3.8) |
| `ssg_layout` | `game` | Cóipeáil seatanna scáileáin go huathoibríoch – Conas a shórtáiltear na cóipeanna: `game` = Fillteán amháin in aghaidh an chluiche / `game_year` = Cluiche, ansin bliain / `year_game` = Bliain, ansin cluiche / `month` = Fillteán amháin in aghaidh na míosa / `flat` = Gach ceann i bhfillteán amháin (3.3.8) |
| `ssg_scope` | `all` | Cóipeáil seatanna scáileáin go huathoibríoch – Cé na cluichí: `all` = Gach ceann a imrím / `only` = Iad siúd sa liosta amháin / `except` = Gach ceann seachas iad siúd sa liosta (3.3.8) |
| `ssg_games` | `[]` | Cóipeáil seatanna scáileáin go huathoibríoch – Liosta cluichí (AppIDanna) (3.3.8) |
| `ssg_play` | air | Cóipeáil seatanna scáileáin go huathoibríoch – Féach nuair a stopaim ag imirt cluiche (3.3.8) |
| `ssg_wait` | 10 | Cóipeáil seatanna scáileáin go huathoibríoch – Soicindí le fanacht tar éis don chluiche críochnú [5–600] (3.3.8) |
| `ssg_every` | 60 | Cóipeáil seatanna scáileáin go huathoibríoch – Féach gach … nóiméad freisin (0 = ná féach) [0–1440] (3.3.8) |
| `ssg_start` | air | Cóipeáil seatanna scáileáin go huathoibríoch – Féach tar éis don chlár tosú freisin (3.3.8) |
| `ssg_past` | air | Cóipeáil seatanna scáileáin go huathoibríoch – Cóipeáil na pictiúir níos sine freisin (3.3.8) |
| `ssg_readable` | air | Cóipeáil seatanna scáileáin go huathoibríoch – Ainmnigh comhaid de réir cluiche agus dáta (3.3.8) |
| `ssg_hidden` | múchta | Cóipeáil seatanna scáileáin go huathoibríoch – Cóipeáil pictiúir cluichí folaithe freisin (3.3.8) |
| `ssg_accounts` | múchta | Cóipeáil seatanna scáileáin go huathoibríoch – Pictiúir gach cuntais Steam ar an ríomhaire seo (3.3.8) |
| `ssg_free_mb` | 1000 | Cóipeáil seatanna scáileáin go huathoibríoch – Fág … MB ar a laghad saor ar an tiomántán (0 = ná seiceáil) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Cóipeáil seatanna scáileáin go huathoibríoch – Teachtaireachtaí faoi sheatanna scáileáin chóipeáilte: `trouble` = Ach nuair a chuaigh rud éigin amú / `all` = Aon uair a cóipeáladh rud éigin / `none` = Riamh (3.3.8) |
| `ssg_desktop` | air | Cóipeáil seatanna scáileáin go huathoibríoch – Teachtaireacht ar an ríomhaire seo (3.3.8) |
| `ssg_phone` | air | Cóipeáil seatanna scáileáin go huathoibríoch – Teachtaireacht ar an bhfón (3.3.8) |
| `room_on` | múchta | Déan spás ar thiomántáin lána – Coinnigh súil ar na tiomántáin agus inis dom nuair atá ceann beagnach lán (3.4.0) |
| `room_mode` | `gb` | Déan spás ar thiomántáin lána – Comhairtear tiomántán mar cheann beagnach lán: `gb` = faoi bhun líon GB / `percent` = faoi bhun sciar den tiomántán (3.4.0) |
| `room_gb` | 50 | Déan spás ar thiomántáin lána – Inis dom faoi bhun … GB saor [1–100000] (3.4.0) |
| `room_percent` | 10 | Déan spás ar thiomántáin lána – Inis dom faoi bhun … faoin gcéad saor [1–90] (3.4.0) |
| `room_goal` | 100 | Déan spás ar thiomántáin lána – Ba chóir an oiread seo GB a bheith saor sa deireadh [1–100000]. Ní mharcálann an clár ach an líon cluichí atá de dhíth chuige seo. Ar thiomántáin bheaga iarrann sé 90 faoin gcéad ar a mhéad. (3.4.0) |
| `room_order` | `mix` | Déan spás ar thiomántáin lána – Mol ar dtús: `mix` = Mór agus gan imirt le fada / `old` = Is faide gan imirt / `size` = Na cinn is mó / `hours` = Na cinn leis an líon is lú uaireanta féin (3.4.0) |
| `room_real` | air | Déan spás ar thiomántáin lána – Bain m’idláil amach ar dtús. Ní féidir ach rití atá nótáilte ag an gclár seo a bhaint amach. Gan é seo, comhairtear cluiche a idláladh inné mar cheann a imríodh inné. (3.4.0) |
| `room_rest` | 90 | Déan spás ar thiomántáin lána – Fanann cluichí a imríodh i ndáiríre sna … lá deireanacha (0 = is cuma) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Déan spás ar thiomántáin lána – Fanann cluichí gan triail ar feadh … lá tar éis suiteála nó nuashonraithe [0–365] (3.4.0) |
| `room_hours` | 0 | Déan spás ar thiomántáin lána – Fanann cluichí le … uair féin nó níos mó (0 = is cuma) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Déan spás ar thiomántáin lána – Ná mol cluichí faoi bhun … MB [0–1000000] (3.4.0) |
| `room_leftovers` | air | Déan spás ar thiomántáin lána – Comhair ar dtús a ndearna Steam dearmad air. Taisce scáthóra, comhaid Cheardlainne agus íoslódálacha cluichí nach bhfuil suiteáilte a thuilleadh. Téann siad chuig an mbosca athchúrsála faoi “Iarsmaí”, ansin ní gá an oiread cluichí a imeacht. (3.4.0) |
| `room_never` | `[]` | Déan spás ar thiomántáin lána – Ná mol na cluichí seo riamh. AppIDanna, scartha le camóga. Tá cnaipe dó sa liosta san fhuinneog agus san aip fóin. (3.4.0) |
| `room_skip` | `""` | Déan spás ar thiomántáin lána – Fág na tiomántáin seo ina n-aonar. Mar shampla D: nó /media/games, roinnt acu scartha le leathstadanna. (3.4.0) |
| `room_every` | 60 | Déan spás ar thiomántáin lána – Féach gach … nóiméad [5–1440] (3.4.0) |
| `room_again` | 7 | Déan spás ar thiomántáin lána – Cuir i gcuimhne dom arís tar éis … lá (0 = uair amháin) [0–365] (3.4.0) |
| `room_desktop` | air | Déan spás ar thiomántáin lána – Teachtaireacht ar an ríomhaire seo (3.4.0) |
| `room_phone` | air | Déan spás ar thiomántáin lána – Teachtaireacht ar an bhfón (3.4.0) |
| `diary_on` | air | Dialann imeartha – Coinnigh an dialann (3.4.1) |
| `diary_min` | 3 | Dialann imeartha – Ní chomhairtear seisiúin níos giorra (nóiméid) [0–120] (3.4.1) |
| `diary_gap` | 10 | Dialann imeartha – Is é an seisiún céanna é fós le sos suas go … nóiméad [0–240]. Le haghaidh atosaithe nó tuairte. Ní chomhairtear an sos féin mar imirt. (3.4.1) |
| `diary_break` | 0 | Dialann imeartha – Cuir sos i gcuimhne dom tar éis … nóiméad (0 = riamh) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Dialann imeartha – Abair liom nuair a bheidh … nóiméad imeartha agam in aon lá amháin (0 = riamh) [0–1440] (3.4.1) |
| `diary_report` | `none` | Dialann imeartha – Seol achoimre: `none` = Riamh / `week` = Gach seachtain, ar an Luan / `month` = Gach mí, ar an gcéad lá (3.4.1) |
| `diary_max` | 24 | Dialann imeartha – Ní chomhairtear seisiúin níos faide (uaireanta) [0–168]. Rinne duine éigin dearmad an cluiche a dhúnadh. 0 = comhairtear gach seisiún. (3.4.1) |
| `diary_day` | 0 | Dialann imeartha – Tosaíonn lá ag … a chlog [0–12]. Le 5, is leis an tráthnóna roimhe oíche imeartha go dtí a ceathair. (3.4.1) |
| `diary_never` | `[]` | Dialann imeartha – Gan a bheith sa dialann. AppIDanna, scartha le camóga: cláir ó Steam a ritheann an lá ar fad, mar shampla. (3.4.1) |
| `diary_keep` | 0 | Dialann imeartha – Déan dearmad ar sheisiúin tar éis … lá [0–36500]. 0 = coinnigh go deo iad. Ní féidir a ndearnadh dearmad air a thabhairt ar ais. (3.4.1) |
| `diary_break_again` | 30 | Dialann imeartha – … agus arís gach … nóiméad (0 = uair amháin) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Dialann imeartha – Achoimre ná roimh … a chlog [0–23] (3.4.1) |
| `diary_desktop` | air | Dialann imeartha – Teachtaireacht ar an ríomhaire seo (3.4.1) |
| `diary_phone` | air | Dialann imeartha – Teachtaireacht ar an bhfón (3.4.1) |
| `trophy_own` | múchta | Caibinéad trófaithe – Cluichí gan cabhair ón gclár seo amháin. Fágann sé ar lár gach cluiche inar rith an mód éachtaí riamh nó ar chríochnaigh sé, chomh fada agus is cuimhin leis an gclár seo. (3.4.3) |
| `trophy_on` | múchta | Caibinéad trófaithe – Lorg cinn nua leis féin (3.4.3) |
| `trophy_hours` | 24 | Caibinéad trófaithe – Féach gach … uair an chloig [1–336] (3.4.3) |
| `trophy_tell` | `none` | Caibinéad trófaithe – Abair é nuair a tháinig ceann annamh: `none` = Riamh / `own` = Cluichí gan cabhair ón gclár seo amháin / `all` = Gach cluiche (3.4.3) |
| `trophy_rare` | 5 | Caibinéad trófaithe – Annamh le haghaidh teachtaireachta: suas go … % de na himreoirí [0.1–50] (3.4.3) |
| `trophy_secret` | air | Caibinéad trófaithe – Taispeáin téacs na n-éachtaí folaithe (3.4.3) |
| `trophy_zero` | air | Caibinéad trófaithe – Comhair éachtaí ag 0.0%. Scríobhann Steam 0.0% freisin nuair atá éacht úrnua nó nuair atá a uimhreacha briste. (3.4.3) |
| `trophy_per_game` | 0 | Caibinéad trófaithe – … de gach cluiche ar a mhéad sa liosta [0–50]. 0 = na 50 is annaimhe de gach cluiche. Comhaireann na suimeanna gach ceann acu i gcónaí. (3.4.3) |
| `trophy_most` | 0 | Caibinéad trófaithe – Fág cluichí le níos mó ná … éacht ar lár [0–10000]. 0 = gan teorainn. Tugann roinnt cluichí na mílte amach in aisce. (3.4.3) |
| `trophy_skip` | `[]` | Caibinéad trófaithe – Fág na cluichí seo ar lár. AppIDanna le camóga eatarthu. Ní chomhairtear sa liosta ná sna suimeanna iad. (3.4.3) |
| `trophy_days` | 30 | Caibinéad trófaithe – Léigh na céatadáin arís tar éis … lá [1–365]. Idir an dá linn ní fhiafraítear ach faoi chluichí le héachtaí nua. Spárálann sé sin go leor fanachta ar Steam agus ortsa i leabharlann mhór. (3.4.3) |
| `trophy_batch` | 50 | Caibinéad trófaithe – Cluichí in aghaidh na ceiste ar Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Caibinéad trófaithe – Sos idir dhá cheist, soicindí [0.5–30] (3.4.3) |
| `trophy_desktop` | air | Caibinéad trófaithe – Teachtaireacht ar an ríomhaire seo (3.4.3) |
| `trophy_phone` | air | Caibinéad trófaithe – Teachtaireacht ar an bhfón (3.4.3) |
| `pile_on` | air | Carn na náire – Coinnigh súil ar an gcarn. Féachann sé cúpla uair sa lá agus nótálann sé uair sa lá cé chomh hard is atá an carn, don chairt agus do na teachtaireachtaí. Ní fhiafraítear aon rud de Steam chuige. (3.4.4) |
| `pile_touch` | 15 | Carn na náire – Imeartha i ndáiríre ar feadh níos lú ná … nóiméad = gan lámh leagtha air riamh [0–600] (3.4.4) |
| `pile_rest` | 60 | Carn na náire – Fágtha i leataobh tar éis … lá gan imirt [1–3650] (3.4.4) |
| `pile_time` | `main` | Carn na náire – Cén t-am críochnaithe a chomhairtear: `main` = Scéal (molta) / `extra` = Scéal le breiseanna / `full` = Gach rud (100%). Má tá sé ar iarraidh, úsáidtear an ceann eile is gaire. Is iad d’amanna féin a bhuann i gcónaí. (3.4.4) |
| `pile_done` | 100 | Carn na náire – Críochnaithe ó … % den am críochnaithe [10–500]. Ní deir Steam an bhfaca tú na creidiúintí deiridh, mar sin caithfear brath ar na huaireanta. Má tá cluiche mícheart, socraigh de láimh sa liosta é. (3.4.4) |
| `pile_full` | air | Carn na náire – Gach éacht = máistrithe. Ach má dhíghlasáil tú féin iad. Ní chomhairtear cluichí inar dhíghlasáil an clár seo éachtaí, ná cluichí nár imir tú riamh. (3.4.4) |
| `pile_guess` | 0 | Carn na náire – Cluichí gan am ar eolas: glac le … uair (0 = fág oscailte) [0–1000]. Úsáidte don am fágtha agus do “críochnaithe”. Marcáiltear amanna den sórt sin le ~. (3.4.4) |
| `pile_igdb` | air | Carn na náire – Fiafraigh de IGDB faoi amanna atá ar iarraidh. Ach le d’eochair IGDB féin saor in aisce, an ceann céanna leis na hamanna críochnaithe sa leabharlann. Gan í ní chomhairtear ach amanna stóráilte agus do chinn féin. (3.4.4) |
| `pile_going` | air | Carn na náire – Tá na cluichí atá á n-imirt agam faoi láthair ar an gcarn freisin (3.4.4) |
| `pile_free` | múchta | Carn na náire – Comhair cluichí saor in aisce (3.4.4) |
| `pile_family` | múchta | Carn na náire – Comhair cluichí ar iasacht ón teaghlach Steam (3.4.4) |
| `pile_never` | `[]` | Carn na náire – Ní ar an gcarn. AppIDanna, scartha le camóga: tagarmharcanna agus uirlisí, mar shampla. (3.4.4) |
| `pile_order` | `near` | Carn na náire – Cad is ceart a chríochnú ansin: `near` = An ceann is faide chun cinn ar dtús / `short` = An t-am is lú fágtha ar dtús / `old` = An ceann is faide ag fanacht ar dtús / `long` = An t-am is mó fágtha ar dtús (3.4.4) |
| `pile_next_max` | 0 | Carn na náire – Ná mol ach cluichí le … uair fágtha ar a mhéad (0 = is cuma) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Carn na náire – Imrím … uair sa tseachtain (0 = ríomh é) [0–168]. Ríofa ó do dhialann imeartha, nó ón dá sheachtain dheireanacha ag Steam fad atá an dialann óg. Ní imirt í an idláil. (3.4.4) |
| `pile_pace_days` | 30 | Carn na náire – Ríomh ó na … lá deireanacha é [7–365] (3.4.4) |
| `pile_cheer` | múchta | Carn na náire – Inis dom nuair a bhíonn cluiche críochnaithe agam (3.4.4) |
| `pile_report` | `none` | Carn na náire – Seol achoimre: `none` = Riamh / `week` = Gach seachtain, ar an Luan / `month` = Gach mí, ar an gcéad lá (3.4.4) |
| `pile_hour` | 9 | Carn na náire – Achoimre ná roimh … a chlog [0–23] (3.4.4) |
| `pile_desktop` | air | Carn na náire – Teachtaireacht ar an ríomhaire seo (3.4.4) |
| `pile_phone` | air | Carn na náire – Teachtaireacht ar an bhfón (3.4.4) |
| `gone_on` | air | Gan a bheith ar díol a thuilleadh – Coinnigh súil ar an siopa leis féin. Is ansin amháin a bhíonn a fhios cén lá a imíonn cluiche. Tógann sé ceist amháin ar Steam do gach 200 cluiche, gan eochair ná logáil isteach. (3.4.7) |
| `gone_tell` | `none` | Gan a bheith ar díol a thuilleadh – Seol teachtaireacht: `none` = Riamh / `gone` = Nuair a imíonn cluiche / `both` = Nuair a imíonn nó a thagann ceann ar ais (3.4.7) |
| `gone_order` | `newest` | Gan a bheith ar díol a thuilleadh – Ord an liosta: `newest` = An ceann is déanaí a d’imigh ar dtús / `name` = De réir ainm / `hours` = Is mó imeartha ar dtús (3.4.7) |
| `gone_wishes` | múchta | Gan a bheith ar díol a thuilleadh – Coinnigh súil ar mo liosta mianta freisin. Ní féidir leat a n-imíonn ansin a cheannach ó Steam ar chor ar bith a thuilleadh. Marcáiltear cluichí den sórt sin sa liosta le croí. (3.4.7) |
| `gone_elsewhere` | air | Gan a bheith ar díol a thuilleadh – Seiceáil an ndíoltar fós i dtír eile é. Fiafraíonn sé de shiopa SAM faoi na cluichí atá ar iarraidh (i SAM, siopa na Breataine). Liostaítear a ndíoltar ansin mar “níl ar fáil i do thír”. Is í do thír féin an ceann atá socraithe don liosta mianta. (3.4.7) |
| `gone_apps` / `gone_tools` | múchta / múchta | Gan a bheith ar díol a thuilleadh – Cláir freisin / Uirlisí freisin (4.0.6) |
| `gone_demos` | múchta | Gan a bheith ar díol a thuilleadh – Taispeántais agus leaganacha tástála freisin. Ní raibh siad ar díol leo féin riamh. Nuair a bhíonn an leathanach siopa imithe, ní insíonn ach an t-ainm cad a bhí ann, mar shampla “Playtest” nó “Demo”. (4.0.6) |
| `gone_family` | múchta | Gan a bheith ar díol a thuilleadh – Comhair cluichí ar iasacht ón teaghlach Steam (3.4.7) |
| `gone_sure` | 12 | Gan a bheith ar díol a thuilleadh – Féach an dara huair tar éis … uair sula gcomhairtear é [0–72]. Bíonn drochlá ag siopa Steam anois is arís. 0 = comhairtear an chéad fhéachaint. (3.4.7) |
| `gone_hours` | 24 | Gan a bheith ar díol a thuilleadh – Féach gach … uair an chloig [6–336] (3.4.7) |
| `gone_batch` | 200 | Gan a bheith ar díol a thuilleadh – Cluichí in aghaidh na ceiste ar Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Gan a bheith ar díol a thuilleadh – Sos idir dhá cheist, soicindí [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Gan a bheith ar díol a thuilleadh – Fág na cluichí seo ar lár. AppIDanna le camóga eatarthu. Ní chomhairtear sa liosta ná sna suimeanna iad. (3.4.7) |
| `gone_desktop` | air | Gan a bheith ar díol a thuilleadh – Teachtaireacht ar an ríomhaire seo (3.4.7) |
| `gone_phone` | air | Gan a bheith ar díol a thuilleadh – Teachtaireacht ar an bhfón (3.4.7) |
| `addon_on` | air | DLCanna do chluichí – Coinnigh praghsanna cothrom le dáta go huathoibríoch. Ceist amháin chuig Steam in aghaidh gach 200 cluiche agus gach 200 DLC, gan eochair ná logáil isteach. (3.4.9) |
| `addon_tell` | `none` | DLCanna do chluichí – Seol teachtaireacht: `none` = Riamh / `sale` = Nuair a bhíonn DLC atá ar iarraidh ar lascaine / `new` = Nuair a bhíonn DLC nua ann / `both` = An dá cheann (3.4.9) |
| `addon_cut` | 50 | DLCanna do chluichí – Ón lascaine seo i % [1–100] (3.4.9) |
| `addon_max` | 0 | DLCanna do chluichí – Suas go dtí an praghas seo amháin (0 = is cuma) [0–1000]. In airgeadra do shiopa. Ní bhaineann sé ach le teachtaireachtaí, taispeánann an liosta gach rud i gcónaí. (3.4.9) |
| `addon_order` | `cut` | DLCanna do chluichí – Ord an liosta: `cut` = An lascaine is mó ar dtús / `price` = Is saoire ar dtús / `name` = De réir ainm / `game` = De réir cluiche / `newest` = An eisiúint is nuaí ar dtús (3.4.9) |
| `addon_games_order` | `near` | DLCanna do chluichí – Ord na gcluichí: `near` = Is lú ar iarraidh ar dtús / `cost` = Is saoire le críochnú ar dtús / `name` = De réir ainm / `hours` = Is mó imeartha ar dtús (3.4.9) |
| `addon_music` | air | DLCanna do chluichí – Cuir fuaimrianta san áireamh (3.4.9) |
| `addon_soon` | múchta | DLCanna do chluichí – Taispeáin DLCanna fógartha freisin (3.4.9) |
| `addon_off` | múchta | DLCanna do chluichí – Taispeáin DLCanna nach féidir a cheannach. Ní chomhairtear riamh iad mar cinn atá ar iarraidh, mar ní féidir le duine ar bith cluiche a chríochnú ar an mbealach sin. (3.4.9) |
| `addon_family` | múchta | DLCanna do chluichí – Comhair cluichí ar iasacht ón teaghlach Steam (3.4.9) |
| `addon_played` | 0 | DLCanna do chluichí – Cluichí a bhfuil … uair ar a laghad acu amháin [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLCanna do chluichí – Féach gach … uair an chloig [6–336] (3.4.9) |
| `addon_days` | 7 | DLCanna do chluichí – Lorg DLCanna nua gach … lá [1–90] (3.4.9) |
| `addon_batch` | 200 | DLCanna do chluichí – Cluichí in aghaidh na ceiste ar Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLCanna do chluichí – Sos idir dhá cheist, soicindí [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLCanna do chluichí – Fág na cluichí seo ar lár. AppIDanna cluichí nó DLCanna aonair, le camóga eatarthu. Ní chomhairtear iad ar an liosta ná sna suimeanna. (3.4.9) |
| `addon_desktop` | air | DLCanna do chluichí – Teachtaireacht ar an ríomhaire seo (3.4.9) |
| `addon_phone` | air | DLCanna do chluichí – Teachtaireacht ar an bhfón (3.4.9) |
| `lo_on` | air | Roghanna tosaithe – Féach leis féin. Léann sé an t-aon chomhad ar an ríomhaire seo. Ní chuirtear aon cheist ar Steam. (3.5.0) |
| `lo_auto` | air | Roghanna tosaithe – Scríobh athruithe a luaithe a dhúntar Steam. Múchta: fanann siad go dtí go mbrúnn tú “Scríobh anois”. Ní dhúntar Steam riamh chuige seo. (3.5.0) |
| `lo_notice` | air | Roghanna tosaithe – Nótáil a n-athraítear lasmuigh den chlár seo. Gan é seo ní féidir aon rud a ndearna Steam dearmad air a thabhairt ar ais. (3.5.0) |
| `lo_order` | `name` | Roghanna tosaithe – Ord an liosta: `name` = De réir ainm / `hours` = Is mó imeartha ar dtús / `changed` = An ceann is déanaí a athraíodh ar dtús (3.5.0) |
| `lo_minutes` | 60 | Roghanna tosaithe – Féach gach … nóiméad [5–1440] (3.5.0) |
| `lo_wait` | 10 | Roghanna tosaithe – Fan … soicind tar éis do Steam dúnadh [0–120] (3.5.0) |
| `lo_hints` | air | Roghanna tosaithe – Abair cad air a bhfuil cuma sciorrtha. Comhartha athfhriotail oscailte, focal faoi dhó, %command% ar iarraidh. Leideanna amháin: ag an gcluiche féin amháin atá a fhios cad a thuigeann sé. (3.5.0) |
| `lo_tools` | múchta | Roghanna tosaithe – Freisin a bhfuil lasmuigh de do leabharlann. Is minic a fhágann cluichí aisíoctha agus uirlisí a roghanna tosaithe ina ndiaidh. Ní ainmníonn Steam anseo ach a n-uimhir. (3.5.0) |
| `lo_keep` | 365 | Roghanna tosaithe – Coinnigh na hathruithe ar feadh … lá (0 = go deo) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Roghanna tosaithe – Cóipeanna de chomhad Steam [1–50]. Déantar ceann roimh gach scríobh. Imíonn an ceann is sine nuair atá níos mó ann. (3.5.0) |
| `lo_desktop` | air | Roghanna tosaithe – Teachtaireacht ar an ríomhaire seo (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Roghanna tosaithe – Sábháil mar theimpléad (3.5.0) |
| `players_on` | air | Líon imreoirí – Féach leis féin. Freagraíonn Steam do chluiche amháin in aghaidh na ceiste. Mar sin fiafraítear faoi leabharlann mhór ina dornáin spréite thar an lá, gan eochair ná logáil isteach. (3.5.2) |
| `players_hours` | 24 | Líon imreoirí – Féach gach … uair an chloig [3–336] (3.5.2) |
| `players_tell` | `none` | Líon imreoirí – Seol teachtaireacht: `none` = Riamh / `wake` = Nuair a dhúisíonn cluiche / `fall` = Nuair a thiteann cluiche ina chodladh / `both` = An dá cheann (3.5.2) |
| `players_order` | `most` | Líon imreoirí – Ord an liosta: `most` = An líon is mó imreoirí ar dtús / `least` = An líon is lú imreoirí ar dtús / `change` = An difríocht is mó ar dtús / `name` = De réir ainm / `hours` = Is mó imeartha ar dtús (3.5.2) |
| `players_tiny` | 20 | Líon imreoirí – Beagnach duine ar bith: níos lú ná … imreoir [2–1000] (3.5.2) |
| `players_big` | 10000 | Líon imreoirí – Plódaithe: ó … imreoir [100–1000000] (3.5.2) |
| `players_rise` | 200 | Líon imreoirí – Ag dúiseacht: … % níos mó ná mar is gnách ar a laghad [20–5000] (3.5.2) |
| `players_fall` | 70 | Líon imreoirí – Ag titim ina chodladh: … % níos lú ná mar is gnách ar a laghad [20–95] (3.5.2) |
| `players_least` | 50 | Líon imreoirí – … agus ag an líon seo imreoirí ar a laghad [1–100000]. Murach sin bheadh ó imreoir amháin go ceathrar ina ruathar 300%. (3.5.2) |
| `players_days` | 14 | Líon imreoirí – Is é an gnáthlíon lár na … lá deireanach [3–60]. Teastaíonn trí lá dá chuid féin ón gclár sular féidir leis a rá cad is gnách do chluiche. (3.5.2) |
| `players_sure` | 3 | Líon imreoirí – Ná comhair ach má tá sé amhlaidh fós tar éis … uair [0–72]. Ag a ceathair ar maidin tá gach cluiche ciúin. 0 = comhairtear an chéad fhéachaint. (3.5.2) |
| `players_played` | múchta | Líon imreoirí – Cluichí a d’imir mé amháin (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | múchta / múchta / múchta | Líon imreoirí – Cláir freisin / Uirlisí freisin / Taispeántais freisin (4.0.6) |
| `players_family` | air | Líon imreoirí – Comhair cluichí ar iasacht ón teaghlach Steam (3.5.2) |
| `players_skip` | `[]` | Líon imreoirí – Fág na cluichí seo ar lár. AppIDanna le camóga eatarthu. Ní chomhairtear sa liosta ná sna suimeanna iad. (3.5.2) |
| `players_batch` | 200 | Líon imreoirí – Cluichí in aghaidh na féachana [20–2000]. Fiafraíonn féachaint uathoibríoch faoin líon seo cluichí, leanann na chéad chinn eile 15 nóiméad níos déanaí. Fiafraíonn an cnaipe fúthu uile. (3.5.2) |
| `players_pause` | 1.5 | Líon imreoirí – Sos idir dhá cheist, soicindí [0.5–30] (3.5.2) |
| `players_keep` | 60 | Líon imreoirí – Coinnigh líon gach lae ar feadh … lá [7–365] (3.5.2) |
| `players_desktop` | air | Líon imreoirí – Teachtaireacht ar an ríomhaire seo (3.5.2) |
| `players_phone` | air | Líon imreoirí – Teachtaireacht ar an bhfón (3.5.2) |
| `cl_on` | air | Sábhálacha i Steam Cloud – Coinnigh an liosta cothrom le dáta. Teastaíonn logáil isteach gréasáin na bpacáistí saor in aisce agus ceist amháin chuig Steam gach uair. (3.5.3) |
| `cl_days` | 3 | Sábhálacha i Steam Cloud – Féach gach … lá [1–90] (3.5.3) |
| `cl_copy` | múchta | Sábhálacha i Steam Cloud – Cóipeáil comhaid nua agus athraithe go huathoibríoch. An chéad uair d’fhéadfadh sé seo tamall a thógáil: cosnaíonn gach cluiche ceist amháin, gach comhad íoslódáil amháin. (3.5.3) |
| `cl_dir` | `""` | Sábhálacha i Steam Cloud – Fillteán do na cóipeanna. Folamh = “Steam-Cloud” i do cháipéisí. Faigheann gach cluiche a fhillteán féin. (3.5.3) |
| `cl_scope` | `all` | Sábhálacha i Steam Cloud – Cé na cluichí: `all` = Gach ceann a bhfuil comhaid sa scamall aige / `only` = Iad siúd sa liosta amháin / `except` = Gach ceann seachas iad siúd sa liosta / `absent` = Cluichí nach bhfuil suiteáilte ar an ríomhaire seo amháin (3.5.3) |
| `cl_games` | `[]` | Sábhálacha i Steam Cloud – Liosta cluichí (AppIDanna). Uimhreacha le camóga, mar shampla 620, 440. Tá an AppID i seoladh leathanach an tsiopa. (3.5.3) |
| `cl_hidden` | múchta | Sábhálacha i Steam Cloud – Cóipeáil comhaid cluichí folaithe freisin. Bheadh a n-ainm ar fhillteán ansin le feiceáil ag cách. (3.5.3) |
| `cl_keep` | 3 | Sábhálacha i Steam Cloud – Leaganacha níos sine de gach comhad le coinneáil [0–50]. Tá siad san fhillteán “_old” de chuid an chluiche. 0 = tagann an leagan nua in ionad an tseancheann. (3.5.3) |
| `cl_recheck` | 14 | Sábhálacha i Steam Cloud – Féach isteach i ngach cluiche arís tar éis … lá [1–365]. Ní thaispeánann liosta Steam ach an líon agus an méid slánaithe. Aimsítear comhad a d’athraigh gan fás ar an mbealach seo. (3.5.3) |
| `cl_file_mb` | 500 | Sábhálacha i Steam Cloud – Fág comhaid níos mó ná … MB ar lár [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Sábhálacha i Steam Cloud – Fág … MB ar a laghad saor ar an tiomántán (0 = ná seiceáil) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Sábhálacha i Steam Cloud – Sos idir dhá cheist, soicindí [0.5–30] (3.5.3) |
| `cl_order` | `size` | Sábhálacha i Steam Cloud – Ord an liosta: `size` = Is mó ar dtús / `name` = De réir ainm / `files` = Is mó comhaid ar dtús / `copied` = Cóipeáilte is déanaí ar dtús (3.5.3) |
| `cl_tell` | `trouble` | Sábhálacha i Steam Cloud – Teachtaireachtaí faoi chomhaid chóipeáilte: `trouble` = Ach nuair a chuaigh rud éigin amú / `all` = Aon uair a cóipeáladh rud éigin / `none` = Riamh (3.5.3) |
| `cl_desktop` | air | Sábhálacha i Steam Cloud – Teachtaireacht ar an ríomhaire seo (3.5.3) |
| `cl_phone` | air | Sábhálacha i Steam Cloud – Teachtaireacht ar an bhfón (3.5.3) |
| `jot_tell` | `none` | Nótaí cluiche – Cuir i gcuimhne dom: `none` = Riamh / `start` = Nuair a thosaíonn cluiche / `stop` = Nuair a chríochnaíonn cluiche / `both` = An dá cheann. Nuair a thosaíonn cluiche feictear a nóta, ag an deireadh fiafraítear díot cár stop tú. Ní chomhairtear cluichí a idlálann an clár seo. (3.5.5) |
| `jot_scale` | `stars` | Nótaí cluiche – Rátálacha mar: `stars` = Cúig réalta, le leatha / `ten` = 1 go 10 / `hundred` = 1 go 100 (3.5.5) |
| `jot_order` | `changed` | Nótaí cluiche – Ord an liosta: `changed` = An ceann is déanaí a athraíodh ar dtús / `name` = De réir ainm / `rating` = An rátáil is fearr ar dtús / `hours` = Is mó imeartha ar dtús (3.5.5) |
| `jot_pinned` | múchta | Nótaí cluiche – Ná cuir ach cluichí pionnáilte i gcuimhne dom (3.5.5) |
| `jot_known` | múchta | Nótaí cluiche – Ag an deireadh ná fiafraigh ach nuair atá nóta ag an gcluiche cheana (3.5.5) |
| `jot_after` | 10 | Nótaí cluiche – Ná fiafraigh ach tar éis an líon seo nóiméad imeartha [0–600] (3.5.5) |
| `jot_again` | 60 | Nótaí cluiche – Taispeáin an nóta céanna arís tar éis … nóiméad ar a luaithe [0–1440] (3.5.5) |
| `jot_show` | 300 | Nótaí cluiche – Carachtair den nóta i dteachtaireacht [20–1000] (3.5.5) |
| `jot_never` | `[]` | Nótaí cluiche – Ná cuir na cluichí seo i gcuimhne dom riamh (AppIDanna le camóga eatarthu) (3.5.5) |
| `jot_desktop` | air | Nótaí cluiche – Teachtaireacht ar an ríomhaire seo (3.5.5) |
| `jot_phone` | múchta | Nótaí cluiche – Teachtaireacht ar an bhfón. Ainmníonn an teachtaireacht an cluiche agus deir sí go bhfuil nóta ann. Níl an méid a scríobh tú inti. (3.5.5) |
| `shops_on` | múchta | Cluichí ó shiopaí eile – Léigh na liostaí leis féin. Ní theastaíonn sé ach do theachtaireachtaí. Gan é, léitear na comhaid nuair a osclaíonn tú an leathanach. (3.5.6) |
| `shops_hours` | 24 | Cluichí ó shiopaí eile – Féach gach … uair an chloig [1–336] (3.5.6) |
| `shops_tell` | `none` | Cluichí ó shiopaí eile – Seol teachtaireacht: `none` = Riamh / `double` = Nuair atá cluiche agam faoi dhó / `wish` = Nuair atá mian agam in áit eile cheana / `both` = An dá cheann (3.5.6) |
| `shops_order` | `name` | Cluichí ó shiopaí eile – Ord an liosta: `name` = De réir ainm / `shop` = De réir siopa / `hours` = Is mó imeartha ar dtús (3.5.6) |
| `shops_epic` | air | Cluichí ó shiopaí eile – Epic Games Launcher. Tá do chluichí suiteáilte ar eolas aige, agus an chuid eile de do leabharlann Epic freisin de ghnáth. (3.5.6) |
| `shops_galaxy` | air | Cluichí ó shiopaí eile – GOG Galaxy (3.5.6) |
| `shops_linked` | air | Cluichí ó shiopaí eile – A bhfuil nasctha le GOG Galaxy freisin. Má tá Epic, Xbox, Ubisoft nó cinn eile nasctha agat i Galaxy, liostaítear a gcluichí freisin. Fágtar Steam ar lár. (3.5.6) |
| `shops_heroic` | air | Cluichí ó shiopaí eile – Heroic Games Launcher. Tá Epic, GOG agus Amazon ar eolas aige, ar Linux agus Mac freisin. (3.5.6) |
| `shops_amazon` | air | Cluichí ó shiopaí eile – Amazon Games (3.5.6) |
| `shops_loose` | air | Cluichí ó shiopaí eile – Déan neamhaird den eagrán le linn comparáide. Ní chomhairtear “Ultimate Edition” ná “GOTY” taobh thiar d’ainm. Marcáiltear meaitseálacha den sórt sin le “is dócha”. Fanann athmháistrithe ina gcluichí dá gcuid féin. (3.5.6) |
| `shops_family` | múchta | Cluichí ó shiopaí eile – Comhair cluichí ar iasacht ón teaghlach Steam (3.5.6) |
| `shops_wishes` | air | Cluichí ó shiopaí eile – Cuir i gcomparáid le mo liosta mianta Steam. Úsáideann sé an liosta mianta mar a léigh an clár seo go deireanach é, mar sin ní fhiafraítear de Steam chuige seo. (3.5.6) |
| `shops_apart` | `[]` | Cluichí ó shiopaí eile – Ná cuir na cluichí seo i gcomparáid riamh. Ainmneacha le camóga eatarthu, do chluichí nach bhfuil iontu ach gur tharla an t-ainm céanna orthu. Déanann deaschliceáil sa liosta an rud céanna. (3.5.6) |
| `shops_desktop` | air | Cluichí ó shiopaí eile – Teachtaireacht ar an ríomhaire seo (3.5.6) |
| `shops_phone` | air | Cluichí ó shiopaí eile – Teachtaireacht ar an bhfón (3.5.6) |
| `comp_on` | air | Cláir do do chluichí – Tosaigh agus dún na cláir go huathoibríoch. Múchta: ní thosaíonn aon rud a thuilleadh. Dúntar a bhfuil oscailte anois tar éis an chluiche fós. (3.5.8) |
| `comp_linger` | 15 | Cláir do do chluichí – Fan tar éis an chluiche (soicindí) [0–600]. Ní dhúnann cluiche a thuairteálann nó a thosaíonn arís laistigh den am seo na cláir. (3.5.8) |
| `comp_grace` | 10 | Cláir do do chluichí – Am chun dúnadh (soicindí) [1–120]. Ina dhiaidh sin meastar nár dhún sé. Le fórsa ach amháin áit ar roghnaigh tú é sin don chlár. (3.5.8) |
| `comp_keep` | 100 | Cláir do do chluichí – Iontrálacha sa stair (0 = dada) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Cláir do do chluichí – Seol teachtaireacht: `none` = Riamh / `trouble` = Ach amháin nuair a théann rud éigin amú / `all` = Gach tús agus gach deireadh (3.5.8) |
| `comp_never` | `[]` | Cláir do do chluichí – Cluichí nach dtosaíonn clár riamh (AppIDanna le camóga eatarthu) (3.5.8) |
| `comp_desktop` | air | Cláir do do chluichí – Teachtaireacht ar an ríomhaire seo (3.5.8) |
| `comp_phone` | múchta | Cláir do do chluichí – Teachtaireacht ar an bhfón (3.5.8) |
| `mods_on` | air | Modanna Ceardlainne – Coinnigh súil ar mo mhodanna. Ceist amháin ar Steam in aghaidh 100 mod, gan eochair agus gan logáil isteach. (3.5.9) |
| `mods_hours` | 12 | Modanna Ceardlainne – Féach gach … uair an chloig [1–336] (3.5.9) |
| `mods_fresh` | 14 | Modanna Ceardlainne – Meastar nuashonraithe le déanaí é ar feadh … lá [1–365] (3.5.9) |
| `mods_sure` | 6 | Modanna Ceardlainne – Ná tuairiscigh mod imithe ach tar éis … uair [0–72]. Faoin am sin caithfidh an dara féachaint an rud céanna a rá. Ní fholaíonn roinnt údar mod ach ar feadh nóiméid fad atá siad ag obair uirthi. (3.5.9) |
| `mods_skip` | `[]` | Modanna Ceardlainne – Fág modanna na gcluichí seo ar lár. Uimhreacha le camóga, mar shampla 620, 440. Tá an AppID i seoladh leathanach an tsiopa. (3.5.9) |
| `mods_copy` | múchta | Modanna Ceardlainne – Cóipeáil modanna nua agus athraithe leis féin. Teastaíonn an oiread céanna spáis arís leis na modanna féin. Taispeánann an liosta cé mhéad é sin. (3.5.9) |
| `mods_dir` | `` | Modanna Ceardlainne – Fillteán do na cóipeanna. Folamh = “Steam-Workshop” i do dhoiciméid. Ann tá fillteán do gach cluiche, agus sa cheann sin fillteán do gach mod. (3.5.9) |
| `mods_scope` | `all` | Modanna Ceardlainne – Cé na cluichí a gcóipeáiltear a modanna: `all` = Gach cluiche le modanna / `only` = Iad siúd sa liosta amháin / `except` = Gach ceann seachas iad siúd sa liosta (3.5.9) |
| `mods_games` | `[]` | Modanna Ceardlainne – Liosta cluichí (AppIDanna). Uimhreacha le camóga, mar shampla 620, 440. Tá an AppID i seoladh leathanach an tsiopa. (3.5.9) |
| `mods_gone_only` | múchta | Modanna Ceardlainne – Ná cóipeáil ach modanna atá imithe. Sábhálann sé go leor spáis, ach is féidir le Steam a bheith níos tapúla agus na comhaid a scriosadh sula dtugann an clár faoi deara. (3.5.9) |
| `mods_hidden` | múchta | Modanna Ceardlainne – Cóipeáil modanna cluichí folaithe freisin. Bheadh a n-ainm ar fhillteán ansin le feiceáil ag cách. (3.5.9) |
| `mods_keep` | 1 | Modanna Ceardlainne – Seanleaganacha de gach mod le coinneáil [0–20]. Tá siad san fhillteán “_old” den chluiche: an bealach ar ais nuair a bhriseann nuashonrú do shábháil. 0 = tagann an leagan nua in ionad an tseancheann. (3.5.9) |
| `mods_item_mb` | 5000 | Modanna Ceardlainne – Fág modanna níos mó ná … MB ar lár [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Modanna Ceardlainne – Fág … MB ar a laghad saor ar an tiomántán (0 = ná seiceáil) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Modanna Ceardlainne – Ord an liosta: `state` = A dteastaíonn aird uaidh ar dtús / `changed` = An ceann is déanaí a athraíodh ar dtús / `name` = De réir ainm / `game` = De réir cluiche / `size` = Is mó ar dtús (3.5.9) |
| `mods_tell` | `none` | Modanna Ceardlainne – Teachtaireachtaí faoi mhodanna: `none` = Riamh / `gone` = Ach nuair atá ceann imithe / `update` = Faoi nuashonruithe amháin / `both` = Faoin dá rud (3.5.9) |
| `mods_desktop` | air | Modanna Ceardlainne – Teachtaireacht ar an ríomhaire seo (3.5.9) |
| `mods_phone` | air | Modanna Ceardlainne – Teachtaireacht ar an bhfón (3.5.9) |
| `dl_on` | air | Íoslódálacha Steam – Coinnigh súil ar íoslódálacha Steam. Léann sé an méid a scríobhann Steam ar an ríomhaire seo ar aon nós, agus coinníonn sé liosta den mhéid a críochnaíodh. Ní cheistítear Steam ar líne chuige. (3.4.6) |
| `dl_yield` | múchta | Íoslódálacha Steam – Tugann an idláil slí d’íoslódálacha. Ach amháin nuair a choinníonn Steam íoslódáil siar toisc go bhfuil rud éigin á idláil. Cuirtear am imeartha, éachtaí agus cártaí trádála ar sos go dtí go mbeidh gach rud lódáilte, ansin leanann siad ar aghaidh leo féin. Má cheadaíonn tú íoslódálacha le linn imeartha in Steam, níl gá leis seo. (3.4.6) |
| `dl_power` | `wait` | Íoslódálacha Steam – Íoslódálacha agus codladh an ríomhaire: `off` = Gan baint acu lena chéile / `wait` = Fanann an ríomhaire ina dhúiseacht go dtí go mbeidh gach rud lódáilte (molta) / `alone` = … agus is féidir le híoslódálacha amháin é a mhúchadh ina dhiaidh sin. Fútsa atá sé cad a tharlaíonn ag an deireadh faoi “Codladh an ríomhaire”; fad nach bhfuil aon rud roghnaithe ansin, ní dhéanann an ríomhaire ach fanacht ina dhúiseacht. Ní chomhairtear íoslódálacha a chuir tú ar sos nó a phleanáil Steam le haghaidh níos déanaí. (3.4.6) |
| `dl_tell` | `none` | Íoslódálacha Steam – Abair liom nuair a bhíonn rud éigin críochnaithe: `none` = Riamh / `each` = Gach cluiche / `all` = Uair amháin, nuair atá gach rud ann (3.4.6) |
| `dl_held` | múchta | Íoslódálacha Steam – Abair liom nuair a choinníonn Steam íoslódáil siar (3.4.6) |
| `dl_unit` | `bytes` | Íoslódálacha Steam – Taispeáin an luas in: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Íoslódálacha Steam – Gníomhaigh tar éis … nóiméad siar [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Íoslódálacha Steam – Tabhair slí ar feadh … nóiméad ar a mhéad [5–1440]. Ina dhiaidh sin leanann an idláil ar aghaidh, agus ní thugann sí slí arís ach d’íoslódáil eile. Mura lódáiltear aon rud cé gur thug sí slí, leanann sí ar aghaidh tar éis 15 nóiméad. (3.4.6) |
| `dl_yield_from` | 0 | Íoslódálacha Steam – Ná tabhair slí ach ó … a chlog [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Íoslódálacha Steam – … go dtí … a chlog [0–23]. Ciallaíonn an uair chéanna faoi dhó an lá ar fad. (3.4.6) |
| `dl_every` | 15 | Íoslódálacha Steam – Agus rud éigin oscailte: féach gach … soicind [5–600] (3.4.6) |
| `dl_calm` | 60 | Íoslódálacha Steam – Seachas sin: féach gach … soicind [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Íoslódálacha Steam – Ná habair liom ach ó … MB [0–1000000] (3.4.6) |
| `dl_tools` | múchta | Íoslódálacha Steam – Comhair uirlisí Steam féin (Proton, redistributables) (3.4.6) |
| `dl_never` | `[]` | Íoslódálacha Steam – Déan neamhaird de na cluichí seo. AppIDanna, scartha le camóga. Ní thaispeántar ná ní thuairiscítear iad, agus ní thugann an idláil slí dóibh. (3.4.6) |
| `dl_keep` | 365 | Íoslódálacha Steam – Coinnigh an liosta ar feadh … lá (0 = go deo) [0–3650] (3.4.6) |
| `dl_desktop` | air | Íoslódálacha Steam – Teachtaireacht ar an ríomhaire seo (3.4.6) |
| `dl_phone` | air | Íoslódálacha Steam – Teachtaireacht ar an bhfón (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | sábhálacha (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Cuardaigh a sábhálacha freisin (molta) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Cluichí a chuir tú féin le Steam (2.5.5) |
| `savegame_nonsteam_hidden` | true | Iad siúd atá folaithe i Steam freisin (2.5.5) |
| `savegame_nonsteam_unknown` | true | Liostaigh iad fiú mura bhfuil áit sábhála ar eolas (2.5.5) |
| `savegame_nonsteam_match` | fillteán | Aimsigh sa bhunachar sonraí (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Seiceáil áiteanna atá ceaptha don leagan Steam amháin freisin (2.5.5) |
| `savegame_nonsteam_folders` | [] | Fillteáin le cluichí eile (scartha le ;) (2.5.5) |
| `savegame_own_games` | [] | Cluichí féin (2.5.5) |
| `savegame_registry_machine` | true | Eochracha do gach úsáideoir ar an ríomhaire freisin (teastaíonn cearta riarthóra chun iad a chur ar ais) (2.5.5) |
| `savegame_registry_mode` | merge | Agus cúltaca á chur ar ais (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Coscán sábháilteachta – KB ar a mhéad in aghaidh an chluiche (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | eagarthóir sábhálacha (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Sábhálacha (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Sábhálacha i bhfocail shimplí, roghchlár cleas agus modanna (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | bailiúcháin shlachtmhara |
| `collections_auto_rules` | [] | rialacha uathoibríocha féin do bhailiúcháin (1.5.3) |
| `collections_min_size` | 2 | an bailiúchán is lú de na rialacha ionsuite (1.5.3) |
| `store_search_facts_limit` | 200 | cluichí a bhfiafraítear fúthu in aghaidh an chliceáil ar “Lódáil amanna críochnaithe agus ProtonDB” i gcuardach an tsiopa (1.9.0) |
| `proton_cache_days` | 30 | laethanta go dtí go bhfiafraítear de ProtonDB faoi chluiche arís (1.9.0) |
| `proton_pause_ms` | 300 | sos idir dhá cheist ar ProtonDB i milleasoicindí (1.9.0) |
| `bundles_auto` | air | Nuashonraigh go huathoibríoch nuair atá an liosta róshean (2.1.1) |
| `bundles_cache_hours` | 24 | Róshean tar éis (uaireanta) (2.1.1) |
| `bundles_full_days` | 14 | Féach trí na huimhreacha go léir arís tar éis (laethanta) (2.1.1) |
| `bundles_pause_ms` | 500 | Sos idir ceisteanna (ms) (2.1.1) |
| `bundles_limit` | 5000 | Rónna ar taispeáint ar a mhéad (0 = gach ceann, 5000 molta) (2.1.1) |
| `bundles_double` | siopa | Déchliceáil (2.1.1) |
| `cart_max_items` | 50 | Ar a mhéad in aghaidh na cliceála (2.1.1) |
| `cart_batch` | 10 | Seolta le chéile (2.1.1) |
| `cart_pause_ms` | 1000 | Sos idir dhá bheartán (ms) (2.1.1) |
| `cart_confirm` | air | Taispeáin an liosta le praghsanna an lae inniu ar dtús (2.1.1) |
| `cart_warn_total` | 50 | Fiafraigh arís os cionn (€, 0 = riamh) (2.1.1) |
| `cart_unmark` | air | Bain na marcanna ina dhiaidh sin (2.1.1) |
| `cart_open` | browser | Ina dhiaidh sin (2.1.1) |
| `pkgs_on` | múchta | Cuir catalóg iomlán na bpacáistí sa taisce (2.1.9) |
| `pkgs_scope` | folaithe | Cé mhéad (2.1.9) |
| `pkgs_stream` | air | Athnuaigh pacáistí athraithe ó liosta athruithe Steam (2.1.9) |
| `pkgs_minutes` | 5 | Féach ar liosta na n-athruithe gach (nóiméad) (2.1.9) |
| `pkgs_full_days` | 30 | Téigh trí gach rud arís tar éis (laethanta) (2.1.9) |
| `pkgs_recent` | 100000 | Na huimhreacha pacáiste is nuaí sa rith gearr (2.1.9) |
| `pkgs_pause_ms` | 500 | Sos idir ceisteanna (ms) (2.1.9) |
| `pkgs_single` | múchta | Taispeáin pacáistí le cluiche amháin i gcuardach na bpacaí freisin (2.1.9) |
| `mkt_on` | múchta | Coinnigh margadh iomlán Steam sa taisce (2.3.8) |
| `mkt_scope` | gach ceann | Cad atá le lódáil (2.3.8) |
| `mkt_auto` | air | Nuashonraigh go huathoibríoch (2.3.8) |
| `mkt_days` | 7 | Nuashonraigh gach (laethanta) (2.3.8) |
| `mkt_pause` | 5 | Sos idir dhá cheist (soicindí) (2.3.8) |
| `mkt_rest_minutes` | 5 | Sos tar éis “an iomarca iarratas” (nóiméid, dúblaítear gach uair) (2.3.8) |
| `mkt_only` | "" | Na cluichí seo amháin (AppIDanna) (2.3.8) |
| `mkt_skip` | "" | Fág na cluichí seo ar lár (AppIDanna) (2.3.8) |
| `mkt_points` | 60 | Seanphraghsanna le coinneáil in aghaidh na míre (2.3.8) |
| `mkt_results` | 1000 | An líon is mó torthaí a thaispeánann cuardach (2.3.8) |
| `mkt_convert` | air | Tiontaigh praghsanna go dtí m’airgeadra (2.3.8) |
| `mh_on` | múchta | Lódáil stair phraghais gach míre (2.4.4) |
| `mh_scope` | gach ceann | Cad atá le lódáil (2.4.4) |
| `mh_own_first` | air | Mo mhíreanna féin roimh gach rud eile (2.4.4) |
| `mh_order` | tairiscintí | Cad a thagann ar dtús (2.4.4) |
| `mh_days` | 0 | Fiafraigh de Steam faoi stair arís (2.4.4) |
| `mh_keep_days` | 0 | Cé mhéad staire a choinneáil (2.4.4) |
| `mh_min_offers` | 0 | Míreanna leis an líon seo tairiscintí ar a laghad amháin (2.4.4) |
| `mh_min_price` | 0.0 | Míreanna ón bpraghas seo amháin (dollair SAM) (2.4.4) |
| `mh_only` | "" | Na cluichí seo amháin (AppIDanna) (2.4.4) |
| `mh_skip` | "" | Fág na cluichí seo ar lár (AppIDanna) (2.4.4) |
| `mh_pause` | 8 | Sos idir dhá cheist (soicindí) (2.4.4) |
| `mh_adapt` | air | Téigh níos moille leis féin tar éis “an iomarca iarratas” (2.4.4) |
| `mh_rest_minutes` | 5 | Sos tar éis “an iomarca iarratas” (nóiméid, dúblaítear gach uair) (2.4.4) |
| `mh_cap_gb` | 10 | Is féidir leis an gcomhad seo fás go dtí (GB) ar a mhéad (2.4.4) |
| `mh_min_free_gb` | 5 | Fág an méid seo saor ar an tiomántán i gcónaí (GB) (2.4.4) |
| `swap_need` | ar iarraidh | Malartaigh cártaí – Faigheann tú (2.6.5) |
| `swap_fair` | ar iarraidh | Malartaigh cártaí – Faigheann an duine eile (2.6.5) |
| `swap_keep` | 1 | Malartaigh cártaí – Cé mhéad de gach cárta a choinníonn tú (2.6.5) |
| `swap_max` | 20 | Malartaigh cártaí – An líon seo malartuithe ar a mhéad in aghaidh na tairisceana (0 = gach ceann) (2.6.5) |
| `swap_foil` | air | Malartaigh cártaí – Malartaigh cártaí scragaill freisin (scragall ar scragall amháin) (2.6.5) |
| `swap_skip_full` | air | Malartaigh cártaí – Fág suaitheantais atá ag an leibhéal is airde cheana ar lár (2.6.5) |
| `swap_keep_theirs` | 1 | Malartaigh cártaí – Cé mhéad de gach cárta a choinníonn an duine eile (2.6.5) |
| `swap_max_loss` | 0.0 | Malartaigh cártaí – D’fhéadfadh do chárta a bheith an méid seo níos luachmhaire ar a mhéad (0 = méid ar bith) (2.6.5) |
| `swap_skip_games` | – | Malartaigh cártaí – Scipeáil na cluichí seo (AppIDanna) (2.6.5) |
| `swap_remember_days` | 3 | Malartaigh cártaí – Cuir cártaí tairisceana a osclaíodh i leataobh ar feadh an líon seo laethanta (0 = ná cuir) (2.6.5) |
| `swap_most` | 50 | Malartaigh cártaí – An líon seo daoine ar a mhéad in aghaidh an chuardaigh (0 = gach duine) (2.6.5) |
| `swap_pause` | 8 | Malartaigh cártaí – Sos idir dhá cheist (soicindí) (2.6.5) |
| `swap_login` | múchta | Malartaigh cártaí – Léigh le do logáil isteach féin (taispeánann sé fardail atá oscailte do chairde amháin freisin) (2.6.5) |
| `swap_fill` | air | Malartaigh cártaí – Ainmnigh na cártaí sa nasc chuig an leathanach trádála (2.6.5) |
| `swap_only` | múchta | Malartaigh cártaí – Ná liostaigh ach daoine le malartuithe oiriúnacha (2.6.5) |
| `swap_hours` | 12 | Malartaigh cártaí – Comhairtear cártaí cairde mar chinn reatha ar feadh an líon seo uaireanta (2.6.5) |
| `swap_people` | [] | Malartaigh cártaí – Cuir duine leis (2.6.5) |
| `swap_hidden` | [] | Malartaigh cártaí – Ná fiafraigh den duine seo riamh (2.6.5) |
| `buy_goal` | `set` | Ceannaigh cártaí atá ar iarraidh – Sprioc: `set` = críochnaigh gach tacar uair amháin / `level` = suas go dtí an leibhéal suaitheantais roghnaithe (4.0.1) |
| `buy_level` | 5 | Ceannaigh cártaí atá ar iarraidh – Bailigh cártaí suas go dtí an leibhéal suaitheantais seo [1–5] (3.2.7) |
| `buy_foil` | múchta | Ceannaigh cártaí atá ar iarraidh – Suaitheantais scragaill freisin (daor) (3.2.7) |
| `buy_min_have` | 1 | Ceannaigh cártaí atá ar iarraidh – Tacair a bhfuil an líon seo cártaí éagsúla ar a laghad agat díobh amháin (0 = tacair nár tosaíodh riamh freisin) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Ceannaigh cártaí atá ar iarraidh – Tacair atá iomlán go dtí an céatadán seo ar a laghad amháin [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Ceannaigh cártaí atá ar iarraidh – Cluichí a bhfuil an líon seo uaireanta ar a laghad acu amháin [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Ceannaigh cártaí atá ar iarraidh – An líon seo tacar in aon turas amháin (0 = iad uile) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Ceannaigh cártaí atá ar iarraidh – Cé na tacair a thagann ar dtús: `fewest` = is lú cártaí ar iarraidh / `cheap` = is saoire / `played` = is mó imeartha ar dtús / `name` = de réir ainm (3.2.7) |
| `buy_max_card` | 0 | Ceannaigh cártaí atá ar iarraidh – Fág tacair a bhfuil cárta níos daoire ná seo iontu ar lár (0 = gan teorainn) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Ceannaigh cártaí atá ar iarraidh – Fág tacair a chosnaíonn níos mó ná seo san iomlán ar lár (0 = gan teorainn) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Ceannaigh cártaí atá ar iarraidh – Ná téigh thar an méid seo in aon turas amháin (0 = gan teorainn) [0–100000] (3.2.7) |
| `buy_skip_drops` | múchta | Ceannaigh cártaí atá ar iarraidh – Fág cluichí a thugann cártaí saor in aisce fós ar lár (3.2.7) |
| `buy_skip_games` | – | Ceannaigh cártaí atá ar iarraidh – Scipeáil na cluichí seo (AppIDanna) (3.2.7) |
| `buy_again_days` | 1 | Ceannaigh cártaí atá ar iarraidh – Ná mol tacar arís go ceann an líon seo laethanta tar éis é a oscailt ag Steam [0–60] (3.2.7) |
| `buy_per_page` | 15 | Ceannaigh cártaí atá ar iarraidh – Cártaí éagsúla ar leathanach Steam amháin [1–100] (3.2.7) |
| `buy_open` | air | Ceannaigh cártaí atá ar iarraidh – Léigh a bhfuil róshean nuair a osclaíonn an leathanach (3.2.7) |
| `buy_pause` | 3 | Ceannaigh cártaí atá ar iarraidh – Sos idir dhá cheist (soicindí) [1–60] (3.2.7) |
| `buy_hours` | 6 | Ceannaigh cártaí atá ar iarraidh – Meastar cártaí agus praghsanna a bheith reatha ar feadh an líon seo uaireanta [1–720] (3.2.7) |
| `buy_all` | air | Ceannaigh cártaí atá ar iarraidh – Léigh praghsanna gach tacair chomhoiriúnaigh sa chúlra, beagán ar bheagán (3.9.8) |
| `buy_all_pause` | 8 | Ceannaigh cártaí atá ar iarraidh – Sos idir dhá cheist sa chúlra (soicindí) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Ceannaigh cártaí atá ar iarraidh – Léigh praghsanna sa chúlra arís tar éis an oiread seo laethanta [1–90] (3.9.8) |
| `fc_by` | `total` | Cuir i gcomparáid le cairde – Comhairtear na háiteanna de réir: `total` = na n-uaireanta go léir / `recent` = na coicíse seo caite (3.1.2) |
| `fc_view` | `friends` | Cuir i gcomparáid le cairde – Taispeáin ar dtús: `friends` = Cairde / `together` = Cara amháin / `games` = Cluiche ar chluiche (3.1.2) |
| `fc_open` | air | Cuir i gcomparáid le cairde – Léigh a bhfuil róshean nuair a osclaíonn an leathanach (3.1.2) |
| `fc_free` | air | Cuir i gcomparáid le cairde – Cuir cluichí saor in aisce a imríodh san áireamh (3.1.2) |
| `fc_private` | air | Cuir i gcomparáid le cairde – Liostaigh cairde gan uaireanta infheicthe freisin (3.1.2) |
| `fc_played` | múchta | Cuir i gcomparáid le cairde – Cluichí atá imeartha ag an mbeirt agaibh amháin (3.1.2) |
| `fc_min_hours` | 0 | Cuir i gcomparáid le cairde – Cluichí: ón oiread seo uaireanta amháin (0 = gach ceann) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Cuir i gcomparáid le cairde – Scipeáil na cluichí seo (AppIDanna) (3.1.2) |
| `fc_most` | 0 | Cuir i gcomparáid le cairde – An líon seo cairde ar a mhéad in aon turas amháin (0 = iad uile) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Cuir i gcomparáid le cairde – Sos idir dhá cheist (soicindí) [0–60] (3.1.2) |
| `fc_hours` | 24 | Cuir i gcomparáid le cairde – Meastar uaireanta cairde a bheith reatha ar feadh an líon seo uaireanta [1–720] (3.1.2) |
| `fc_hidden` | [] | Cuir i gcomparáid le cairde – Ná fiafraigh den duine seo riamh (3.1.2) |
| `ng_kind` | `any` | Oíche chluichí – Cad is féidir leis a dhéanamh: `any` = Gach cluiche il-imreoirí / `online` = Ar líne / `coop` = Le chéile (comhoibriú) / `versus` = In aghaidh a chéile / `couch` = Ar aon tolg amháin / `lan` = I líonra logánta (3.6.7) |
| `ng_show` | `any` | Oíche chluichí – Cé aige a bhfuil sé: `any` = Gach rud a oibríonn / `all` = Tá sé ag cách / `share` = Is leor cóip amháin / `buy` = Tá sé ar iarraidh ag duine éigin (3.6.7) |
| `ng_sort` | `played` | Oíche chluichí – Ord: `played` = Is mó uaireanta le chéile / `fresh` = Is ar éigean imeartha ar dtús / `liked` = Léirmheasanna is fearr ar dtús / `name` = De réir ainm / `price` = Is saoire ar dtús (3.6.7) |
| `ng_played` | `any` | Oíche chluichí – Imeartha go dtí seo: `any` = Nua agus aitheanta / `new` = Nua do chách / `known` = Tá aithne ag cách air (3.6.7) |
| `ng_missing` | 1 | Oíche chluichí – Mol ceannach nuair atá an cluiche ar iarraidh ag an líon seo daoine ar a mhéad (0 = riamh) [0–10] (3.6.7) |
| `ng_price` | 0 | Oíche chluichí – Mol ceannach suas go dtí an praghas seo in aghaidh an duine (0 = praghas ar bith) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Oíche chluichí – Léirmheasanna: an oiread seo faoin gcéad dearfach ar a laghad (0 = is cuma) [0–100] (3.6.7) |
| `ng_share` | air | Oíche chluichí – Comhair cluichí le Remote Play Together, áit ar leor cóip amháin (3.6.7) |
| `ng_free` | air | Oíche chluichí – Taispeáin cluichí saor in aisce a chaithfidh duine éigin a chur leis fós (3.6.7) |
| `ng_most` | 2000 | Oíche chluichí – Fiafraigh den siopa faoin líon seo cluichí ar a mhéad [100–20000] (3.6.7) |
| `ng_open` | air | Oíche chluichí – Léigh a bhfuil ar iarraidh chomh luath is a athraíonn an grúpa (3.6.7) |
| `ng_names` | air | Oíche chluichí – Abair sa téacs cóipeáilte cé aige a bhfuil cluiche ar iarraidh (3.6.7) |
| `ng_skip` | – | Oíche chluichí – Scipeáil na cluichí seo (AppIDanna) (3.6.7) |
| `ng_hours` | 24 | Oíche chluichí – Tá an méid a dúirt an siopa i bhfeidhm ar feadh an líon seo uaireanta [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Cuir éachtaí i gcomparáid – Comhairtear na háiteanna de réir: `unlocked` = éachtaí díghlasáilte / `perfect` = cluichí ag 100% / `average` = meánchríochnú (3.2.6) |
| `fa_view` | `friends` | Cuir éachtaí i gcomparáid – Taispeáin ar dtús: `friends` = Cairde / `together` = Cara amháin / `games` = Cluiche ar chluiche (3.2.6) |
| `fa_show` | `all` | Cuir éachtaí i gcomparáid – Taispeáin ó chara amháin: `all` = gach cluiche / `theirs` = tá níos mó ag do chara / `mine` = tá níos mó agatsa (3.2.6) |
| `fa_open` | air | Cuir éachtaí i gcomparáid – Léigh a bhfuil róshean nuair a osclaíonn an leathanach (3.2.6) |
| `fa_secret` | múchta | Cuir éachtaí i gcomparáid – Taispeáin téacs na n-éachtaí folaithe (3.2.6) |
| `fa_started` | múchta | Cuir éachtaí i gcomparáid – Cluichí atá tosaithe ag an mbeirt agaibh amháin (3.2.6) |
| `fa_min_total` | 0 | Cuir éachtaí i gcomparáid – Cluichí: ón oiread seo éachtaí amháin (0 = gach ceann) [0–5000] (3.2.6) |
| `fa_unplayed` | múchta | Cuir éachtaí i gcomparáid – Fiafraigh faoi chluichí gan am imeartha freisin (níos mó ceisteanna chuig Steam) (3.2.6) |
| `fa_most` | 0 | Cuir éachtaí i gcomparáid – An líon seo cairde ar a mhéad in aon turas amháin (0 = iad uile) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Cuir éachtaí i gcomparáid – Sos idir dhá cheist (soicindí) [0–60] (3.2.6) |
| `fa_single` | 50 | Cuir éachtaí i gcomparáid – Mura bhfreagraíonn Steam ach cluiche ar chluiche: fiafraigh faoin oiread seo cluichí in aghaidh an charad ar a mhéad (0 = ceann ar bith) [0–500] (3.2.6) |
| `fa_hours` | 72 | Cuir éachtaí i gcomparáid – Meastar éachtaí cairde a bheith reatha ar feadh an líon seo uaireanta [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Mód féinscriosta – Lasc shábháilteachta (soicindí, 120 ar a laghad) (2.6.6) |
| `boom_what` | `idle` | Mód féinscriosta – Cineál féinscriosta. Ciallaíonn “dáiríre”: tosaíonn Steam an cluiche amhail is gur chliceáil tú Play. Fanann cláir, uirlisí agus cluichí a bhfuil nuashonrú de dhíth orthu fós amuigh, agus gach rud a choinníonn na cosaintí amuigh freisin. B’fhéidir go mbeidh ort féin cluichí a ritheann trí thosaitheoir eile a dhúnadh. `idle` = Idlálann an leabharlann iomlán / `real` = Gach cluiche suiteáilte dáiríre / `both` = An dá cheann: na cinn suiteáilte dáiríre, an chuid eile ag idláil (3.0.2) |
| `boom_phone` | múchta | Mód féinscriosta – Tá cead ag fóin an mód seo a thosú. Múchta (molta): ní féidir le fón ar bith é a thosú, fiú fón riarthóra. Oibríonn stopadh i gcónaí. Ní féidir an lasc seo a athrú ach anseo ar an ríomhaire. (3.0.2) |
| `boom_real_pause` | 5.0 | Mód féinscriosta – Fíorchluichí: sos idir dhá cheann (soicindí) (3.0.2) |
| `boom_real_max` | 0 | Mód féinscriosta – Fíorchluichí: ar a mhéad (0 = gach ceann) (3.0.2) |
| `boom_real_grace` | 10 | Mód féinscriosta – Fíorchluichí: am chun dúnadh leo féin (soicindí) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Mód féinscriosta – Cad a thosaíonn (2.6.6) |
| `boom_excluded` | múchta | Mód féinscriosta – Tosaigh cluichí eisiata freisin (2.6.6) |
| `boom_wave` | 10 | Mód féinscriosta – Cluichí in aghaidh na toinne (2.6.6) |
| `boom_wave_pause` | 1.0 | Mód féinscriosta – Sos idir dhá thonn (soicindí) (2.6.6) |
| `boom_minutes` | 0 | Mód féinscriosta – Deireadh tar éis (nóiméid, 0 = go dtí go stopfaidh mé é) (2.6.6) |
| `boom_min_free_mb` | 0 | Mód féinscriosta – Coscán éigeandála: deireadh faoi bhun (MB de chuimhne shaor, 0 = múchta) (2.6.6) |
| `boom_low_priority` | air | Mód féinscriosta – Fág an próiseálaí do Windows agus don loga ar dtús (2.6.6) |
| `boom_resume` | air | Mód féinscriosta – Lean ar aghaidh ina dhiaidh sin leis an rud a bhí ag rith roimhe (2.6.6) |
| `boom_backup` | air | Mód féinscriosta – Déan cúltaca de shocruithe agus de bhunachair sonraí roimh thosú (2.6.6) |
| `boom_beat_seconds` | 1.0 | Mód féinscriosta – Loga tuairte: nótáil an staid gach (soicind) (2.6.6) |
| `boom_keep_logs` | 10 | Mód féinscriosta – Logaí tuairte le coinneáil (2.6.6) |
| `mw_on` | air | Aláram praghais – Seiceáil praghsanna an liosta faire (molta) (2.6.1) |
| `mw_minutes` | 30 | Aláram praghais – Seiceáil gach … nóiméad (2.6.1) |
| `mw_desktop` | air | Aláram praghais – Teachtaireacht ar an ríomhaire seo (2.6.1) |
| `mw_phone` | air | Aláram praghais – Teachtaireacht ar an bhfón (2.6.1) |
| `mw_quiet` | múchta | Aláram praghais – Uaireanta ciúine: gan aláram le linn an ama seo (2.6.1) |
| `mw_quiet_from` | 22 | Aláram praghais – Ciúin ó (uair) (2.6.1) |
| `mw_quiet_to` | 8 | Aláram praghais – Ciúin go dtí (uair) (2.6.1) |
| `mw_quiet_do` | níos déanaí | Aláram praghais – Aláraim ó na huaireanta ciúine (2.6.1) |
| `mw_new_drop` | 10 | Aláram praghais – Inis dom nuair a thiteann sé … % (0 = ná hinis) (2.6.1) |
| `mw_new_rise` | 0 | Aláram praghais – Inis dom nuair a ardaíonn sé … % (0 = ná hinis) (2.6.1) |
| `mw_new_days` | 7 | Aláram praghais – Comhairtear an t-athrú laistigh de (2.6.1) |
| `mw_new_once` | múchta | Aláram praghais – Buail uair amháin, ansin múch (2.6.1) |
| `mw_source` | is ísle | Aláram praghais – Cén praghas a chomhairtear (2.6.1) |
| `mw_confirm` | 1 | Aláram praghais – Ná buail ach tar éis an líon seo seiceálacha as a chéile (2.6.1) |
| `mw_rearm` | 3 | Aláram praghais – Réidh le bualadh arís nuair atá an praghas imithe siar … % (2.6.1) |
| `mw_more` | 10 | Aláram praghais – Buail arís má bhogann an praghas … % eile (0 = ná buail) (2.6.1) |
| `mw_repeat_hours` | 0 | Aláram praghais – Cuir i gcuimhne dom gach … uair fad a mhaireann sé (0 = ná cuir) (2.6.1) |
| `mw_min_sold` | 0 | Aláram praghais – Ná buail ach má díoladh an líon seo ar a laghad i 24 uair (2.6.1) |
| `mw_pause` | 8 | Aláram praghais – Sos idir dhá cheist (soicindí) (2.6.1) |
| `mw_adapt` | air | Aláram praghais – Téigh níos moille leis féin tar éis “an iomarca iarratas” (2.6.1) |
| `mw_rest_minutes` | 5 | Aláram praghais – Sos tar éis “an iomarca iarratas” (nóiméid, dúblaítear gach uair) (2.6.1) |
| `mw_log_most` | 200 | Aláram praghais – Cé mhéad seanaláram a choinneáil (2.6.1) |
| `cleanup_steam_leftovers` | air | Iarsmaí Steam |

## Cianrialtán fóin
| Eochair | Réamhshocrú | Brí |
|---|---|---|
| `remote_enabled` | múchta | air/Múchta |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | Seoladh sa chód QR; folamh = an chéad cheann (líonra baile) |
| `remote_tls` | air | criptiú |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | athnuachan teastais |
| `remote_relay` (2.1.6) | múchta | Sa bhaile agus ar an mbóthar |
| `remote_relay_url` | – | Seoladh an bhosca poist |
| `remote_relay_access` / `remote_relay_key` | – | Dhá eochair an bhosca poist, stóráilte criptithe |
| `remote_relay_actions` | air | Rialú ar an mbóthar freisin (múchta: féachaint amháin) |
| `remote_relay_login` | air | Logáil isteach Steam ar an mbóthar freisin |
| `remote_relay_log` | air | Taispeáin an loga ar an mbóthar freisin |
| `remote_phones` (2.5.7) | – | Na fóin phéireáilte lena n-eochracha agus a gcearta, stóráilte criptithe |
| `remote_new_role` | `control` | Cearta fón nuaphéireáilte (`read`, `control`) |
| `remote_relay_admin` | air | Tá cead ag fóin riarthóra fóin a bhainistiú ar an mbóthar freisin |
| `remote_control_login` | air | Tá cead ag fóin le “Rialú” logáil isteach i Steam freisin |
| `remote_control_settings` (2.9.8) | air | Tá cead ag fóin le “Rialú” socruithe an chláir a athrú. Teastaíonn fón riarthóra i gcónaí ó leathanaigh faoi rochtain, logálacha isteach agus seirbhísí eile. |
| `remote_sync_phones` (3.1.5) | air | Roinneann fóin phéireáilte a bhfuil cead acu socruithe a athrú socruithe an ríomhaire seo |
| `remote_friends` (3.2.1) | `all` | Tá cead ag fóin an chomparáid le cairde a fheiceáil: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Téann ainmneacha agus uaireanta do chairde ansin ón ríomhaire seo chuig an bhfón, thar an líne chriptithe i gcónaí. Ní stórálann an fón aon chuid de. |
| `remote_friend_achievements` (3.2.6) | `same` | Tá cead ag fóin comparáid na n-éachtaí a fheiceáil: `same` = Mar an gcéanna leis na huaireanta / `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Téann ainmneacha do chairde agus a n-éachtaí ansin ón ríomhaire seo chuig an bhfón, thar an líne chriptithe i gcónaí. Taispeánann Steam an dá rud do chách ar aon nós, agus ní stórálann an fón aon chuid de. |
| `remote_night` (3.6.7) | `same` | Tá cead ag fóin an oíche chluichí a fheiceáil: `same` = Mar an gcéanna leis na huaireanta / `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Téann ainmneacha do chairde agus na cluichí atá acu ón ríomhaire seo chuig an bhfón ansin, thar an líne chriptithe i gcónaí. Taispeánann Steam an dá rud do chách ar aon nós, agus ní stórálann an fón aon chuid de. |
| `remote_paid` (3.3.0) | `admin` | Cé na fóin a bhfuil cead acu na praghsanna íoctha a fheiceáil: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Téann an méid a cheannaigh tú agus an méid a chosain sé ansin ón ríomhaire seo chuig na fóin sin, thar an líne chriptithe amháin. Ní léitear ná ní sheoltar aon sonraí íocaíochta. |
| `remote_wishes` (3.3.3) | `all` | Cé na fóin a bhfuil cead acu an liosta mianta a fheiceáil: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Téann an liosta, a phraghsanna agus do mhianta ansin ón ríomhaire seo chuig na fóin sin, thar an líne chriptithe amháin. Teastaíonn fón a bhfuil cead rialaithe aige chun mian a athrú. |
| `remote_saves` (3.3.4) | `all` | Cé na fóin a bhfuil cead acu na cúltacaí sábhála a fheiceáil: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Ní théann chuig na fóin sin ach ainmneacha na gcluichí agus dáta agus méid na gcúltacaí, riamh comhad. Is féidir le fón a bhfuil cead rialaithe aige cúltaca a thosú freisin. |
| `remote_level` (3.3.5) | `all` | Cé na fóin a bhfuil cead acu an leibhéal Steam a fheiceáil: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Téann do leibhéal, do XP agus suaitheantais an bhealaigh is saoire chuig na fóin sin. Is féidir le fón a bhfuil cead rialaithe aige iarraidh ar an ríomhaire fiafraí de Steam arís freisin. |
| `remote_steam_check` (3.3.7) | `all` | Tá cead ag fóin seiceáil Steam a fheiceáil: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Ní thaispeánann an leathanach ach cé na freagraí atá mar a bhíothas ag súil leo, riamh cad atá iontu. |
| `remote_shots` (3.3.8) | `all` | Cé na fóin a bhfuil cead acu a fheiceáil cé mhéad seat scáileáin atá ann: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Ní théann chuig na fóin sin ach ainmneacha na gcluichí, uimhreacha, dátaí agus méideanna. Is féidir le fón a bhfuil cead rialaithe aige pictiúir nua a chur á gcóipeáil freisin. |
| `remote_shot_pics` (3.3.8) | `off` | Cé na fóin a bhfuil cead acu pictiúir bheaga de na seatanna scáileáin a fheiceáil: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Múchta go dtí go gcasann tú air é, mar is féidir le seatanna scáileáin comhráite nó ainmneacha a thaispeáint. Ní sheoltar ach réamhamharc beag Steam, thart ar 200 picteilín ar leithead, thar an líne chriptithe, agus ach nuair a osclaíonn tú cluiche san aip. Ní stórálann an fón é. |
| `remote_room` (3.4.0) | `all` | Cé a fheiceann na tiomántáin agus na cluichí suiteáilte: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Faigheann an fón ainm gearr gach tiomántáin, a spás saor, agus ainm, méid, uaireanta féin, imirt dheireanach agus aois an chúltaca sábhála do gach cluiche. Gan fillteáin. Ní féidir aon rud a dhíshuiteáil ón bhfón. |
| `remote_diary` (3.4.1) | `all` | Cé a fheiceann an dialann imeartha: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Faigheann an fón cathain a d’imir tú cén cluiche agus cá fhad, agus fíoruaireanta do leabharlainne. Ní féidir aon rud a athrú ná a scriosadh ón bhfón. |
| `remote_trophies` (3.4.3) | `all` | Caibinéad trófaithe ar fhóin: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Faigheann an fón ainmneacha na n-éachtaí is annaimhe agat lena gcluichí, na pointí agus na suimeanna. Fanann cluichí folaithe amuigh. |
| `remote_pile` (3.4.4) | `all` | Cé a fheiceann carn na náire: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Faigheann an fón ainmneacha do chluichí lena staid, d’uaireanta féin, an t-am críochnaithe agus cathain a d’imir tú i ndáiríre go deireanach. Is féidir leis staid cluiche a shocrú freisin. |
| `remote_gone` (3.4.7) | `all` | Cluichí nach bhfuil ar díol a thuilleadh ar fhóin: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Faigheann an fón ainmneacha na gcluichí seo, ó cathain atá siad imithe agus d’uaireanta iontu, agus ar iarratas cinn do liosta mianta freisin. Fágtar cluichí folaithe ar lár. |
| `remote_addons` (3.4.9) | `all` | DLCanna do chluichí ar fhóin: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Faigheann an fón ainmneacha agus praghsanna na DLCanna atá ar iarraidh, agus cé mhéad DLC de gach cluiche atá agat. Fanann cluichí folaithe amuigh. |
| `remote_launch` (3.5.0) | `control` | Roghanna tosaithe ar fhóin: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Le léamh amháin: is féidir le roghanna tosaithe clár ar bith a thosú, mar sin ní athraítear ach ar an ríomhaire iad. Dubhaítear pasfhocail agus eochracha iontu, fágtar cluichí folaithe ar lár. |
| `remote_players` (3.5.2) | `all` | Líon imreoirí ar fhóin: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Faigheann an fón ainmneacha do chluichí, cé mhéad duine atá á n-imirt agus d’uaireanta féin. Fanann cluichí folaithe amuigh. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud ar fhóin: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Feiceann fóin na cluichí le líon agus méid a gcomhad, ní ainmneacha comhad ná ábhar riamh. Téann na cóipeanna chuig an ríomhaire i gcónaí. Fanann cluichí folaithe amuigh. |
| `remote_jotter` (3.5.5) | `control` | Nótaí cluiche ar fhóin: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Faigheann an fón gach ar scríobh tú, do rátálacha, na staideanna agus d’uaireanta, criptithe i gcónaí. Ní choinníonn sé aon chuid de. Is féidir le fóin a bhfuil cead rialaithe acu scríobh freisin. Fágtar cluichí folaithe ar lár. |
| `remote_shops` (3.5.6) | `all` | Cluichí ó shiopaí eile ar fhóin: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Faigheann an fón na hainmneacha, na siopaí, cibé an bhfuil cluiche suiteáilte, d’uaireanta agus an meaitseáil le Steam. Ní fhaigheann sé fillteán riamh. Fanann cluichí folaithe amuigh. |
| `remote_companions` (3.5.8) | `control` | Cláir do chluichí ar fhóin: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Feiceann an fón ainmneacha na gclár, an bhfuil siad oscailte agus cad a tharla go deireanach, ní comhad ná fillteán riamh. Is féidir le fóin a bhfuil cead rialaithe acu clár a chasadh air nó a mhúchadh. Ní féidir leo ceann a chur leis ná a thosú. |
| `remote_mods` (3.5.9) | `all` | Modanna Ceardlainne ar fhóin: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Feiceann fóin na modanna lena staid agus lena méid, riamh fillteán den ríomhaire seo. Críochnaíonn cóipeanna ar an ríomhaire i gcónaí. Fanann cluichí folaithe folaithe. |
| `remote_downloads` (3.4.6) | `all` | Cé a fheiceann íoslódálacha Steam: `all` = Gach fón péireáilte / `control` = Fóin le “Rialú” nó “Riarthóir” amháin / `admin` = Fóin riarthóra amháin / `off` = Gan fón, an ríomhaire seo amháin. Faigheann an fón ainmneacha agus méideanna a bhfuil á lódáil agus lódáilte ag Steam, an luas, agus an bhfuil an idláil ag tabhairt slí. Gan fillteáin. Is féidir le fón a bhfuil cead rialaithe aige ligean don idláil slí a thabhairt nó leanúint ar aghaidh. |
| `remote_read_log` | air | Tá cead ag fóin le “Féachaint amháin” an loga a fheiceáil |
| `remote_phone_note` | air | Teachtaireacht ar an ríomhaire seo nuair a phéireáiltear fón |
| `remote_away_days` | 0 | Logáil amach fóin nach bhfacthas leis an líon seo laethanta (0 = riamh) |
| `remote_patch_show` (2.9.4) | air | Taispeáin dáta an nuashonraithe slándála d’fhóin Android |
| `remote_patch_days` | 90 | Marcáil nuashonruithe slándála níos sine ná an líon seo laethanta (0 = riamh) |
| `remote_relay_pair` (2.7.2) | air | Péireáil fóin nua tríd an mbosca poist |
| `remote_invite_minutes` | 10 | Péireáil ó áit ar bith: nóiméid go dtí go n-éagann an cód QR |
| `remote_invite_phones` | 1 | Péireáil ó áit ar bith: fóin a ligeann cód QR amháin isteach |
| `chat_on` (2.5.8) | air | Teachtaire idir an ríomhaire seo agus na fóin |
| `chat_between` | air | Tá cead ag fóin scríobh chuig a chéile |
| `chat_read_only` | air | Tá cead ag fóin nach bhfuil cead acu ach féachaint scríobh |
| `chat_road` | air | Ar an mbóthar freisin, thar do bhosca poist Cloudflare |
| `chat_receipts` | air | Inis do na daoine eile cad atá léite agam |
| `chat_sound` | air | Fuaim do theachtaireachtaí nua |
| `chat_secret` | múchta | Clúdaigh teachtaireachtaí nua (an-rúnda) |
| `chat_enter` | air | Seolann Enter, déanann Shift + Enter líne nua |
| `chat_note` | `name` | Fógra do theachtaireachtaí nua (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Scriosann teachtaireachtaí nua iad féin tar éis a léite (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Scrios teachtaireachtaí ar an ngléas seo tar éis (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Fanann teachtaireachtaí gan seachadadh ar feadh (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Eochair litreach nua tar éis (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Na socruithe céanna ar gach gléas: Comhroinnte ón teachtaire (`note` = Fógra do theachtaireachtaí nua, `receipts` = Inis do na daoine eile cad atá léite agam, `secret` = Clúdaigh teachtaireachtaí nua (an-rúnda), `burn` = Scriosann teachtaireachtaí nua iad féin tar éis a léite, `keep` = Scrios teachtaireachtaí ar an ngléas seo tar éis, `keys` = Eochair litreach nua tar éis, `groups` = Athraigh grúpaí ó gach gléas) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Na socruithe céanna ar gach gléas: Comhroinnte ó na socruithe eile (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | air | Coinnigh stair na bpingeanna |
| `ping_keep_days` | 365 | Coinnigh pingeanna ar feadh (laethanta). 0 = go deo. Coinnítear na 4,000 tomhas is nuaí ar a mhéad. |
| `nb_way` (2.9.6) | `calm` | Cathain ba chóir don teachtaireacht teacht? `calm` = Comhcheangailte, a luaithe nach dtagann aon rud nua isteach (molta), `every` = Comhcheangailte, ag eatramh seasta, `daily` = Comhcheangailte, uair sa lá, `each` = Láithreach, gach ceann aonair (go leor teachtaireachtaí) |
| `nb_kinds` | `free, game` | Cad a chomhcheanglaítear: `free` = Pacáistí nua saor in aisce curtha leis, `game` = Shroich cluiche a sprioc, `other` = Gach rud eile (imeachtaí Steam, praghsanna, briseadh idirlín …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Dada nua le (nóiméid) / Ach ná fan níos faide ná (nóiméid) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Eatramh (nóiméid) / Ag an uair seo (0–23) |
| `nb_names` | 5 | Ainmnigh an líon seo pacáistí nó cluichí (0 = an líon amháin) |
| `nb_ver_way` (4.0.2) | `pace` | Leaganacha nua den chlár seo: `pace` = An chéad cheann láithreach, na cinn eile le chéile (molta), `daily` = Comhcheangailte, uair sa lá, `each` = Láithreach, gach ceann aonair (go leor teachtaireachtaí) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | An chéad teachtaireacht eile tar éis (uaireanta) ar a luaithe / Ag an uair seo (0–23) |
| `push_enabled` (1.8.8) | múchta | Seol teachtaireachtaí chuig an bhfón |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Cad ba chóir a thuairisciú: `game` = Shroich cluiche a sprioc, `finished` = Gach rud críochnaithe, `stopped` = Stoptha agus obair fós le déanamh, `standby` = Ag fanacht le cluichí nua, `free` = Pacáistí nua saor in aisce curtha leis, `notice` = Imeachtaí Steam (díolacháin, greamáin, dátaí), `offline` = Aláram: níl teacht ar an ríomhaire a thuilleadh, `started` = Tosaíodh rud éigin |
| `push_topic` | – | Cainéal príobháideach (coinnigh faoi rún é mar phasfhocal) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | freastalaí ntfy / Comhartha rochtana (roghnach) |
| `push_offline_minutes` / `push_offline_running` | 30 / air | Aláram as líne tar éis (nóiméid) / Aláram as líne ach fad atá rud éigin ag rith |
| `push_names` / `push_pc_name` | air / múchta | Luaigh ainmneacha na gcluichí / Luaigh ainm an ríomhaire seo |
| `push_collect_minutes` | 5 | Bailigh cluichí críochnaithe ar feadh (nóiméid, 0 = inis láithreach) |
| `push_priority` | 3 | Tábhacht (1 = gan fuaim, 5 = práinneach) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | múchta / 22 / 8 | Uaireanta ciúine: tagann siad gan fuaim / Ciúin ó (uair) / Ciúin go dtí (uair) |
| `push_alarm_loud` | múchta | Tá cead ag an aláram as líne bualadh fiú an uair sin |
| `push_day_max` | 100 | Teachtaireachtaí sa lá ar a mhéad |
| `push_click` | air | Osclaíonn tapáil ar theachtaireacht ár n-aip fóin |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | múchta | Nuacht chuig Discord, Telegram agus eile – Seol nuacht anseo (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Cad ba chóir a thuairisciú: `game` = Shroich cluiche a sprioc, `finished` = Gach rud críochnaithe, `stopped` = Stoptha agus obair fós le déanamh, `standby` = Ag fanacht le cluichí nua, `free` = Pacáistí nua saor in aisce curtha leis, `event` = Imeachtaí Steam (díolacháin, greamáin, dátaí), `check` = Sreang rabhaidh: coinnigh súil ar an am imeartha, `limit` = Tá gach áit Steam tógtha, `net` = Briseadh idirlín, `morning` = Tuairisc na maidine, `price` = Aláram praghais, `giveaway` = Cluichí saor in aisce i siopaí eile, `release` = Féilire eisiúintí, `news` = Nuacht do chluichí, `power` = Codladh an ríomhaire, `started` = Tosaíodh rud éigin, `paid` = Praghsanna íoctha (3.3.0), `cards` = Faire cártaí (3.3.1), `wish` = Liosta mianta agus aláram margaí (3.3.3), `saves` = Cúltacaigh sábhálacha go huathoibríoch (3.3.4), `level` = Leibhéal Steam (3.3.5), `steam` = Seiceáil Steam (3.3.7), `shots` = Cóipeáil seatanna scáileáin go huathoibríoch (3.3.8), `room` = Déan spás ar thiomántáin lána (3.4.0), `diary` = Dialann imeartha (3.4.1), `trophy` = Caibinéad trófaithe (3.4.3), `pile` = Carn na náire (3.4.4), `download` = Íoslódálacha Steam (3.4.6), `gone` = Gan a bheith ar díol a thuilleadh (3.4.7), `addon` = DLCanna do chluichí (3.4.9), `players` = Líon imreoirí (3.5.2), `cloud` = Sábhálacha i Steam Cloud (3.5.3), `mods` = Modanna Ceardlainne (3.5.9), `shops` = Cluichí ó shiopaí eile (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | air | Luaigh ainmneacha na gcluichí |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | múchta | Tagann i gcónaí gan fuaim |
| `out_discord_url` / `out_discord_card` | – / air | Discord: URL an webhook (coinnigh faoi rún é) / Mar chárta daite in ionad gnáth-théacs |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Comhartha do bhota / Uimhir an chomhrá nó @channel / Topaic grúpa (uimhir, 0 = dada) |
| `out_home_way` | `panel` | Home Assistant: Tagann sé mar: `panel` = Nóta i Home Assistant, `notify` = Teachtaireacht chuig gléas (notify), `event` = Imeacht d’uathoibriúcháin, `webhook` = Webhook (gan chomhartha) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Seoladh Home Assistant / Comhartha rochtana fadsaolach / Seirbhís, ar nós mobile_app_my_phone / ID an webhook (coinnigh faoi rún é) |
| `out_web_url` / `out_web_token` | – | Do sheoladh féin (webhook): Seoladh (https://…) / Comhartha rochtana (roghnach, seolta mar Bearer) |
| `out_web_form` | `json` | Formáid: `json` = JSON le gach sonra, `slack` = Slack (Mattermost agus Rocket.Chat freisin), `text` = Gnáth-théacs |
| `out_home_alive` / `out_web_alive` | 0 | Comhartha beatha gach (nóiméad, 0 = dada) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | múchta / 22 / 8 | Uaireanta ciúine: tagann siad gan fuaim / Ciúin ó (uair) / Ciúin go dtí (uair) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / múchta / 200 | Bailigh cluichí críochnaithe ar feadh (nóiméid, 0 = inis láithreach) / Luaigh ainm an ríomhaire seo / Teachtaireachtaí sa lá ar a mhéad |
| `phone_login` (2.0.3) | air | Logáil isteach Steam leis an bhfón: Ceadaigh logáil isteach leis an bhfón |
| `phone_login_keep` | air | Coinnigh an logáil isteach seo criptithe agus athnuaigh léi féin í |
| `phone_login_notify` | air | Inis don fhón nuair atá logáil isteach de dhíth |
| `phone_login_screen` | air | Taispeáin an cód QR ar scáileán an ríomhaire |
| `phone_login_warn` | air | Tabhair rabhadh go luath nuair nach féidir leis an logáil isteach í féin a athnuachan a thuilleadh |
| `phone_login_minutes` | 5 | Fan leis an gceadú (nóiméid) (1–30) |
| `phone_login_name` | – | Ainm a thaispeánann Steam don ríomhaire seo (folamh = uathoibríoch) |
| `morning_enabled` (1.9.6) | air | Tuairisc na maidine: Seol an tuairisc |
| `morning_hour` / `morning_minute` | 8 / 0 | Uair (0–23) / Nóiméad (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | Ar na laethanta seo |
| `morning_late_hours` | 6 | Bhí an ríomhaire múchta: seol fós í suas leis an líon seo uaireanta níos déanaí (0 = in am amháin) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Cad atá inti: `hours` = Uaireanta imeartha, `games` = Cluichí leis an líon is mó uaireanta, `free` = Cluichí nua saor in aisce, `ach` = Éachtaí nua, `errors` = Earráidí, `now` = Cad atá ag rith anois, `total` = Am imeartha iomlán, `joke` = Focal scoir |
| `morning_top` | 3 | Ainmneacha in aghaidh na líne ar a mhéad |
| `morning_skip_empty` | múchta | Ná seol aon rud nuair nár tharla aon rud |
| `morning_phone` / `morning_desktop` | air / múchta | Teachtaireacht ar an bhfón / Teachtaireacht ar an ríomhaire seo |
| `morning_push_names` | múchta | Seol ainmneacha cluichí freisin tríd an bhfreastalaí brú eachtrach (ntfy) |

## Cúntóirí AI (MCP)
| Eochair | Réamhshocrú | Brí |
|---|---|---|
| `ai_enabled` | múchta | Cúntóirí AI air/múchta |
| `ai_control` | múchta | ceadaigh rialú (múchta = léamh amháin) |
| `ai_port` | 8766 | port (127.0.0.1 amháin) |
| `ai_key` | – | eochair an chríochphointe |
| `ai_blocked_tools` | `[]` | Cad is féidir le AI a úsáid: Bain tic de rud éigin agus ní fheiceann aon aip AI é a thuilleadh. Gach rud ticeáilte = molta. |
| `ai_max_page` | 200 | Uasmhéid iontrálacha in aghaidh an fhreagra (10–1000) |
| `ai_lock_tries` | 10 | Eochracha míchearta go dtí go nglasálann sé (3–100) |
| `ai_lock_seconds` | 60 | Am glasála i soicindí (10–3600) |
| `ai_plugin_link` | múchta | Lig d’eisínteacht/breiseán Claude an seoladh agus an eochair a aimsiú leis féin (comhad do do chuntas úsáideora amháin) |

## Eisínteacht brabhsálaí (2.7.8)

Taispeánann sí ar leathanaigh Steam i do bhrabhsálaí cá bhfuil cluiche anseo: uaireanta, sprioc, éachtaí, ag rith nó gan a bheith. Tosaíonn nó stopann cliceáil amháin é.

| Eochair | Réamhshocrú | Brí |
|---|---|---|
| `browser_enabled` | múchta | Lig an eisínteacht brabhsálaí isteach |
| `browser_control` | air | Tá cead ag an eisínteacht cluichí a thosú agus a stopadh. Múchta: ní dhéanann sí ach féachaint. Ní féidir léi éachtaí a dhíghlasáil riamh, agus fanann cluichí a d’fhág tú ar lár amuigh. |
| `browser_port` | 8767 | port (127.0.0.1 amháin) |
| `browser_key` | – | eochair an chríochphointe |
| `browser_lock_tries` | 10 | Eochracha míchearta go dtí go nglasálann sé (3–100) |
| `browser_lock_seconds` | 60 | Am glasála i soicindí (10–3600) |

## Líne na n-orduithe & mód freastalaí (1.5.5)
| Eochair | Réamhshocrú | Brí |
|---|---|---|
| `cli_enabled` | air | Freagraíonn an fhuinneog seo líne na n-orduithe (molta) |
| `cli_achievements` | air | Tá cead ag orduithe díghlasáil éachtaí a thosú (gach uair le --yes amháin) |
| `server_start` | `playtime` | Tosaíonn an mód freastalaí `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Nóiméid le fanacht le Steam agus lena logáil isteach ag an tús (0 = go deo) |
| `server_check_seconds` | 60 | Soicindí idir dhá fhéachaint an bhfuil Steam fós ann (0 = riamh) |
| `server_status_minutes` | 30 | Nóiméid idir dhá líne stádais sa loga (0 = riamh) |
| `server_exit_when_done` | múchta | Críochnaigh an mód freastalaí nuair nach bhfuil aon rud fágtha le déanamh |
| `server_remote` | air | Freastalaíonn mód freastalaí ar an gcianrialtán fóin freisin (nuair atá sé air) |
| `server_ai` | air | Freastalaíonn mód freastalaí ar chúntóirí AI freisin (nuair atá siad air) |

## Taiscí
**Gach rud faoi Socruithe → “Taisce & catalóg Steam”:** bhí na roghanna d’fhardal, stair, praghsanna margaidh, beartanna cluichí, ProtonDB, am críochnaithe, rátaí éachtaí, teaghlach, cláir cheannais, pingeanna agus pictiúir scaipthe ar leathanaigh agus ar fhuinneoga eile. Bhog siad anseo, sórtáilte de réir ábhair; d’fhan do luachanna go léir mar a bhí. (2.4.3)

| Eochair | Réamhshocrú | Brí |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = i gcuimhne amháin, atógtha tar éis gach tosaithe (1.3.1) |
| `catalog_memory` | `auto` | cé mhéad de chatalóg Steam atá in RAM: `full` = gach rud, `part` = an chuid ghníomhach amháin, `auto` = braitheann sé ar an RAM ionsuite (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: gach rud in RAM ón oiread seo GB ar aghaidh (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: aipeanna a bhfanann a sonraí iomlána in RAM (500–400000) |
| `cache_refresh` | `{}` | riail athnuachana in aghaidh na taisce: `auto`, `never` nó gach N `minutes`/`hours`/`days` nuair atá sí iomlán; íosteorainn 60 nóim (catalóg, seiceáil próifíle, Pacáistí saor in aisce) nó 15 nóim (1.3.1) |
| `catalog_prices` | `false` | coinnigh an praghas reatha agus an praghas is ísle riamh do gach aip íoctha sa chatalóg, uair amháin sa lá ar a mhéad (1.3.1) |
| `profile_scan_scope` | `catalog` | cé na cluichí a chlúdaíonn seiceáil phróifíl Steam: `library` = do leabharlann amháin, `catalog` = do leabharlann, ansin an chuid eile de chatalóg Steam (molta); fanann a freagraí úr ar feadh 7 lá ar a laghad is cuma cad a deir `cache_refresh` (1.4.6) |
| `profile_page_delay` | `2.0` | soicindí idir dhá leathanach siopa de sheiceáil phróifíl Steam, 1–60 (1.4.6) |

## Sceidil idlála
| Eochair | Réamhshocrú | Brí |
|---|---|---|
| `schedule_enabled` | `false` | sceidil air/múchta (1.3.8) |
| `schedule_rules` | `[]` | suas le 50 riail: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = Dé Luain), `start`/`end` (`HH:MM`, deireadh roimh thús = thar mheán oíche, cothrom = lá iomlán), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = gan athrú) |
| `schedule_modes` | `{}` | in aghaidh na feidhme: `outside` (`pause`, `stop`, `ignore`) agus `auto_start` |
| `schedule_log` | `true` | scríobh gach athrú sa loga |
| `schedule_apply_parallel` | `true` | is féidir le rialacha líon na gcluichí ag an am céanna a laghdú |

## Loga
| Eochair | Réamhshocrú | Brí |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | roinn an loga ag an méid seo, 0 = riamh |
| `log_keep_files` | 3 | seanchodanna a choinnítear, 0 = gach ceann |

## Eagarthóir staitisticí & éachtaí (1.3.7)
| Eochair | Réamhshocrú | Brí |
|---|---|---|
| `stats_editor_enabled` | `true` | tairg eagarthóir na staitisticí (deaschliceáil → *Cuir staitisticí in eagar*) |
| `stats_confirm` | `always` | fiafraigh roimh shábháil: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | cloígh le híosmhéid/uasmhéid an chluiche |
| `stats_respect_increment_only` | `true` | cloígh le “ní féidir ach méadú” (`false` = rabhadh amháin) |
| `stats_respect_max_change` | `true` | tabhair rabhadh faoi léimeanna níos mó ná mar a cheadaíonn an cluiche in aghaidh an tsábhála |
| `stats_edit_protected` | `false` | athraigh staitisticí cosanta ar aon nós |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | taispeáin staitisticí cosanta / meánrátaí |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | tabhair rabhadh ó athrú an oiread seo faoin gcéad / an méid seo, 0 = riamh |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | déan cúltaca roimh shábháil / cúltacaí a choinnítear in aghaidh an chluiche, 0 = gach ceann |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | taispeáin *Athshocraigh gach rud* / athshocraigh éachtaí freisin |
| `stats_save_wait_seconds` | 5 | soicindí le fanacht go dtí go mbíonn sé sábháilte ag Steam |
| `stats_float_decimals` | 2 | ionaid dheachúlacha taispeánta |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | fiafraigh roimh dhíghlasáil/ghlasáil / lódáil céatadáin dhomhanda |
| `achv_default_filter` | `all` | scagaire ag oscailt: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | athraigh éachtaí cosanta ar aon nós |
| `achv_allow_closed` | `false` | Bain triail as éachtaí DLCanna atá ar iarraidh agus cinn chartlannaithe freisin (2.5.9) |

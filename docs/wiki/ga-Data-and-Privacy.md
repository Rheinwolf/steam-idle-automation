# Sonraí agus príobháideachas

## Cá bhfuil mo shonraí?

De réir réamhshocraithe in **`Documents/Steam Idle Automation`** – comhroinnte ag gach leagan. Is féidir *Socruithe → Fillteán sonraí* a athrú go: in aice leis an gclár (iniompartha), fillteán sonraí aipe an chórais, nó fillteán ar bith a roghnaíonn tú. Cóipeáiltear comhaid atá ann cheana, ní scriostar aon rud.

## Comhaid

| Comhad | Ábhar |
|---|---|
| `config.json` | gach socrú |
| `done.json` / `achievements_done.json` | cluichí críochnaithe (ionas gur féidir leat stopadh agus leanúint ar aghaidh) |
| `claimed_free.json` | pacáistí saor in aisce éilithe agus scipeáilte, áiritheoir gníomhachtuithe |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | taiscí de shonraí siopa Steam; sábháiltear `free_cache.json` agus `appdetails_cache.json` go hinléite, iontráil amháin in aghaidh na líne (0.9.5) |
| `steam_catalog.json` (1.1.9) | gach taisce, ina bhfillteán féin (réamhshocrú `<data folder>\cache`, inathraithe sna socruithe); nua in 1.1.9: `steam_catalog.json` = gach aip ar Steam lena líon éachtaí |
| `steam_cache.db` (1.3.1) | gach taisce in aon chomhad SQLite amháin i bhfillteán na taisce (catalóg, seiceáil phróifíle, cuardach na bPacáistí saor in aisce, sonraí siopa, praghsanna, clibeanna, cineálacha ceadúnais); glactar leis na taiscí JSON thuas uair amháin agus scriostar ansin iad. *Socruithe → Bainistiú taisce*: athnuaigh, scrios, easpórtáil mar JSON, cuimhne amháin |
| `store_pictures.db` (2.1.4) | Pictiúir chluichí (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Liosta cluichí, teaghlach Steam, liosta mianta, fardal, praghsanna margaidh, stoc an róbait trádála, leaganacha is nuaí na modanna |
| `ping_history` / `steam_cache.db` (2.3.3) | Stair ping. Cá fhad a theastaigh ón bhfón agus ón ríomhaire chun a chéile a fhreagairt. Taispeánann an aip fóin é. Níl sé ann ach anseo, mar sin ní athraíonn “Athnuaigh” aon rud agus tá scriosadh críochnaitheach. |
| `net_history` / `steam_cache.db` (2.8.5) | Bristí idirlín: tús, deireadh, fad agus cad a fuair an chomparáid le Steam. Níl sé ann ach anseo, mar sin tá scriosadh críochnaitheach. |
| `store_pictures.db` (1.7.4) | Pictiúir de shiopa iomlán Steam, ach amháin má chas tú air iad |
| `family.json` (1.6.9) | Teaghlach Steam: baill, cluichí comhroinnte, imeartha is déanaí |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Loga athruithe, lódáilte ó GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Catalóg na bpacáistí: gach pacáiste de chuid Steam: ainm, praghas, ábhar, iad siúd lasmuigh den siopa freisin. Fiafraíonn Athnuaigh faoi phraghsanna agus athruithe agus ní scriosann sé aon rud. |
| `price_history` / `steam_cache.db` (2.3.8) | Staireanna praghais: cad a chosain míreanna roimhe seo agus cad ab fhiú d’fhardal. Marcálann Athnuaigh mar shean iad, fiafraíonn an chéad amharc eile de Steam arís; ní chailltear aon rud. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Stair an fhardail: Cé mhéad de gach mír a bhí agat agus cathain, le praghsanna. Níl sí ann ach anseo, mar sin ní athraíonn “Athnuaigh” aon rud agus tá scriosadh críochnaitheach. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Margadh Steam: gach mír ar mhargadh Steam le praghas agus tairiscintí. Siúlann Athnuaigh tríd an margadh arís agus ní scriosann sé aon rud. |
| `market_history.db` (2.4.4) | Staireanna praghais an mhargaidh: Cad a chosain gach mír ar mhargadh Steam roimhe seo, i gcomhad dá cuid féin (market_history.db). Leanann athnuachan ag lódáil a bhfuil ar iarraidh. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Liosta do chairde agus cártaí trádála na ndaoine ar chuir tú thú féin i gcomparáid leo. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Do liosta cairde agus uaireanta do chairde ina gcluichí, mar a thaispeánann Steam do chách iad. Téann ainmneacha agus uaireanta do chairde ón ríomhaire seo go dtí an fón ansin, i gcónaí thar an líne chriptithe. Ní stórálann an fón aon chuid de. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Cé mhéad éacht atá ag do chairde ina gcluichí, mar a thaispeánann Steam do chách iad. Téann ainmneacha do chairde agus a n-éachtaí ón ríomhaire seo go dtí an fón ansin, i gcónaí thar an líne chriptithe. Taispeánann Steam an dá rud do chách ar aon nós, agus ní stórálann an fón aon chuid de. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Do ghrúpaí sábháilte don oíche chluichí: ainm agus SteamIDanna na gcairde ann, agus cé a raibh tic leo is déanaí. Coinnítear a ndeir an siopa faoi chluiche ar feadh cúpla uair an chloig. Fanann sé ar an ríomhaire seo. Téann ainmneacha do chairde agus cé na cluichí atá acu ón ríomhaire seo go dtí an fón ansin, i gcónaí thar an líne chriptithe. Taispeánann Steam an dá rud do chách ar aon nós, agus ní stórálann an fón aon chuid de. |
| `purchases.json` (3.3.0) | Do cheannacháin Steam: lá, ainm, praghas agus uimhir an idirbhirt, agus cén cluiche a roghnaigh tú d’ainm. Gan sonraí íocaíochta. Fanann sé ar an ríomhaire seo. |
| `card_watch.json` (3.3.1) | Do gach cuntas Steam: cathain a d’fhéach an faire cártaí is déanaí, cé na cluichí a raibh cártaí fágtha acu agus cé na cinn a stop tú de láimh. Fanann sé ar an ríomhaire seo. |
| `wish_prices.json` (3.3.3) | Do gach cuntas Steam: do phraghsanna mianta, na praghsanna is ísle de na cluichí ar do liosta mianta agus cé na tairiscintí ar insíodh duit fúthu. Fanann sé ar an ríomhaire seo. |
| `steam_level.json` (3.3.5) | Do gach cuntas Steam: do leibhéal, do XP lá i ndiaidh lae agus cé mhéad suaitheantas atá agat. Fanann sé ar an ríomhaire seo. |
| `steam_check.json` (3.3.7) | Cad a tharla do gach ceist chuig Steam, cá fhad a thóg an freagra, cathain a bhí sé ceart go deireanach agus cén cuntas Steam a bhí i gceist. Ní deir sé riamh cad atá sna freagraí. Fanann sé ar an ríomhaire seo. |
| `shot_guard.json` (3.3.8) | Cé na seatanna scáileáin a cóipeáladh, faoi cé na hainmneacha, agus fillteán gach cluiche. Gan pictiúir. Fanann sé ar an ríomhaire seo. |
| `room_guard.json` (3.4.0) | Cé na tiomántáin a tuairiscíodh mar bheagnach lán, agus cathain. Fanann sé ar an ríomhaire seo. |
| `play_diary.json` (3.4.1) | Cé na cluichí a d’imir tú féin, ó cathain go cathain. Fanann sé ar an ríomhaire seo; is féidir le fóin phéireáilte féachaint air mura múchann tú é sin. |
| `trophies.json` (3.4.3) | D’éachtaí díghlasáilte lena n-ainmneacha agus cé chomh hannamh is atá siad, liosta amháin in aghaidh an chuntais Steam. Fanann sé ar an ríomhaire seo; is féidir le fóin phéireáilte féachaint air mura múchann tú é sin. |
| `shame_pile.json` (3.4.4) | Na staideanna a shocraigh tú de láimh agus cé chomh hard is a bhí an carn gach lá, in aghaidh an chuntais Steam. Fanann sé ar an ríomhaire seo; is féidir le fóin phéireáilte féachaint air mura múchann tú é sin. |
| `gone_games.json` (3.4.7) | Cad a dúirt siopa Steam go deireanach faoi gach ceann de do chluichí, ó cathain atá cluiche imithe agus na hathruithe is déanaí, in aghaidh an chuntais Steam. Fanann sé ar an ríomhaire seo; is féidir le fóin phéireáilte féachaint ar an liosta mura múchann tú é sin. |
| `addons.json` (3.4.9) | DLCanna do chluichí, na praghsanna deireanacha is eol, cé acu is leat agus cé acu atá nua, in aghaidh an chuntais Steam. Fanann sé ar an ríomhaire seo; is féidir le fóin phéireáilte féachaint ar na liostaí mura múchann tú é sin. |
| `launch_options.json` (3.5.0) | Roghanna tosaithe Steam mar a léigh an clár go deireanach iad, a bhfuil ag fanacht le scríobh agus athruithe na bliana seo caite, in aghaidh an chuntais Steam. Tá cóipeanna de chomhad Steam ó roimh gach scríobh san fhillteán `launch_backups` in aice leis. Is féidir pasfhocail a bheith sa dá cheann má chuir tú cinn i rogha tosaithe. Fanann siad ar an ríomhaire seo. |
| `players_now.json` (3.5.2) | Cé mhéad duine a bhí ag imirt gach ceann de do chluichí: an uimhir dheireanach, an uimhir is fearr gach lá, an ceann is airde a chonacthas agus na teachtaireachtaí fúthu. Ní fhiafraítear de Steam ach faoi uimhir cluiche, riamh le do chuntas. |
| `cloud_saves.json` (3.5.3) | Cé acu de do chluichí a bhfuil comhaid i Steam Cloud acu, cé mhéad agus cé chomh mór, agus cé acu a cóipeáladh cathain. Tá na cóipeanna féin san fhillteán a roghnaigh tú. Fiafraíonn an clár de leathanach Steam féin le do logáil isteach ghréasáin, agus ní fhaigheann aon duine eile amach faoi. |
| `jotter.json` (3.5.5) | Cad a scríobh tú faoi gach cluiche, do rátáil, an bhfuil sé pionnáilte agus cathain a d’athraigh tú go deireanach é. I gcás nótaí scriosta ní fhanann ach an t-am, ionas nach dtugann cóip níos sine ar ais iad. Ní théann aon chuid de chuig Steam ná áit ar bith eile. |
| `other_shops.json` (3.5.6) | Cluichí na siopaí eile mar a léadh go deireanach iad: ainm, siopa, cibé suiteáilte, d’uaireanta ansin, agus cé na comhoiriúnachtaí ar insíodh duit fúthu cheana. Gan fillteáin agus gan logálacha isteach. Ní théann aon chuid de chuig Steam, chuig na siopaí ná áit ar bith eile. |
| `companions.json` (3.5.8) | Na cláir a chuir tú leis: ainm, comhad, roghanna tosaithe, fillteán, cluichí agus cad a tharlaíonn ag an deireadh, móide stair na dtosuithe agus na ndeireadh. Fanann sé ar an ríomhaire seo; ní fhaigheann fóin ach ainmneacha agus staideanna. |
| `mod_watch.json` (3.5.9) | Do mhodanna Ceardlainne: uimhir, ainm, cluiche, méid, athrú deireanach, ó cathain atá ceann imithe, agus cé acu a bhfuil cóip acu. Fanann sé ar an ríomhaire seo; ní fhiafraítear de Steam ach le huimhreacha na modanna. Tá na cóipeanna san fhillteán a roghnaigh tú. |
| `languages/` (3.6.0) | Teangacha a fuair tú níos déanaí. Lódálann an clár ó GitHub iad. Is féidir leat comhaid teanga de do chuid féin a chur ansin, agus fágann nuashonruithe ina n-aonar iad (3.6.5). |
| `downloads.json` (3.4.6) | Cé na cluichí a d’íoslódáil Steam, le méid, fad agus luas, ar feadh bliana mura roghnaíonn tú a mhalairt. Fanann sé ar an ríomhaire seo; is féidir le fóin phéireáilte féachaint air mura múchann tú é sin. |
| `friend_status.json` (3.2.9) | Do stádas Steam ó roimh an rith, do gach cuntas Steam, ionas go dtagann sé ar ais fiú tar éis cliste. Fanann sé ar an ríomhaire seo. |
| `card_buy` / `steam_cache.db` (3.2.7) | Do shuaitheantais, na cártaí iontu agus cé mhéad atá ar na cinn atá ar iarraidh ar an margadh. |
| `game_news` / `steam_cache.db` (3.2.4) | teidil agus na chéad fhocail de na postálacha is déanaí faoi do chluichí. Má fholmhaítear é, líonann sé é féin arís; fanann marcanna léite agus réaltaí. |
| `market_watch.json` (2.6.1) | Liosta faire / Aláram praghais |
| `own_games.json` (1.7.2) | do chluichí féin sna nóiméid dheireanacha, ionas nach nglacann an chéad chlár eile leo mar ghléas eile |
| `eta_stats.json` | cad a d’fhoghlaim an meastachán ama |
| `window_python.json` | cá raibh an fhuinneog an uair dheireanach (monatóir, suíomh, méid, uasmhéadaithe/lánscáileán) |
| `first_seen.json` | cathain a chonacthas cluiche den chéad uair (cosaint aisíocaíochta) |
| `own_prices.json` | do phraghsanna féin (sprioc praghais in aghaidh na huaire) |
| `own_times.json` (1.6.4) | d’amanna críochnaithe féin |
| `rank_hunter.json` (1.9.5) | am imeartha iomlán tomhaiste agus an freagra is déanaí ó Steam Ladder; d’áit ag gach amharc (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | cuimhne an fhaireora agus an aláraim margaí |
| `release_calendar.json` (2.8.1) | dátaí an fhéilire eisiúintí, a bhfuil tuairiscithe cheana, cluichí balbhaithe |
| `news_marks.json` (3.2.4) | Nuacht faoi do chluichí: cé na postálacha a léigh tú, cluichí le réalta agus cluichí folaithe |
| `perfect_games.json` (3.2.0) | cluichí ag 100 % lena líon éachtaí, agus cé acu a chaill é |
| `free_live.json` (1.8.4) | aimsithe beo agus pacáistí saor in aisce nach bhfuil amuigh fós (liosta athruithe Steam) |
| `phone_push.json` (1.8.8) | brúfhógraí atá fós ag fanacht, líon an lae inniu agus am an aláraim as líne |
| `morning_report.json` (1.9.6) | Pictiúr de do leabharlann do thuairisc na maidine, agus an tuairisc is déanaí |
| `messenger.json`, `messenger_post.json` (2.5.8) | Teachtaire: eochracha agus comhráite an ríomhaire seo, criptithe, agus litreacha séalaithe atá fós ag fanacht lena léitheoir |
| `rgb_restore.json` (2.0.9) | Seansoilsiú an ríomhaire, ionas gur féidir leis teacht ar ais; níl sé ann ach fad atá an clár á rialú |
| `steam_login_profile/phone_login.json` (2.0.3) | Logáil isteach Steam leis an bhfón: Coinnigh an logáil isteach seo criptithe agus athnuaigh leis féin í |
| `keys_redeemed.json` | eochracha fuascailte, **folaithe** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | teastas an chianrialtáin fóin |
| `steam_idle.log` (+ codanna) | comhad loga |
| `self_destruct_….log` (2.6.6) | Mód féinscriosta: logaí cliste, ceann in aghaidh an ritha |
| `self_destruct_backup/` (2.6.6) | Mód féinscriosta: cóipeanna de shocruithe, liostaí agus bunachair shonraí ó roimh na trí thosú dheireanacha |
| `accounts/` (1.5.9) | liostaí agus socruithe na gcuntas nach bhfuil in úsáid, fillteán amháin in aghaidh an chuntais, rúin criptithe; coinníonn `steam_backup/` cúltacaí shocruithe Steam. Níl sa phacáiste aistrithe ach sonraí logála isteach an chuntais atá in úsáid |
| `version_backups/`, `version_back_*.json` (2.2.0) | Íosghrádú: Cóipeáil socruithe agus liostaí roimh íosghrádú |
| `screenshots/` (1.6.3) | cúltacaí de sheatanna scáileáin scriosta (athraíonn `shots_backup_dir` an fillteán). Fiafraítear de Steam faoi ainmneacha míreanna Ceardlainne gan do chuntas agus coinnítear sa taisce iad |
| `control_….json` (1.5.5) | conas a aimsíonn líne na n-orduithe an clár atá ag rith (port agus eochair aonuaire, inléite agatsa amháin, scriosta nuair a chríochnaíonn an clár) |
| `savegames/`, `collections_backup/` | cúltacaí, na cinn uathoibríocha freisin (3.3.4) |
| `location.json` (in aghaidh an úsáideora) | cén fillteán sonraí atá gníomhach |

## Comhaid inléite, shórtáilte (1.1.7)

Sábháiltear gach comhad JSON go hinléite, iontráil amháin in aghaidh na líne, leis na hiontrálacha sórtáilte A go Z agus 0 go héigríoch (AppIDanna de réir luacha: 9, 10, 100). Cuirtear iontráil nua, mar shampla cluiche nuasheiceáilte, ina háit in ionad ag an deireadh. Coinníonn liostaí a bhfuil a n-ord tábhachtach (rialacha bailiúcháin, torthaí cuardaigh, amlínte) a n-ord. Ní athraítear an comhad loga.

## Sábháil shlán agus téarnamh (1.0.2)

- Scríobhtar gach comhad ar dtús i gcomhad sealadach le hainm uathúil, seiceáiltear é, agus ansin amháin a chuirtear ina áit é. Fágann cliseadh, gearradh cumhachta nó diosca lán an leagan roimhe slán.
- Roimh gach sábháil coinnítear an leagan maith deireanach mar `<file>.bak` (cóip amháin in aghaidh an chomhaid). Má tá comhad damáistithe ag an tosú, aischuireann an clár ó `.bak` go huathoibríoch é, coinníonn sé an ceann damáistithe mar `<file>.corrupt` agus insíonn sé duit é.
- Má theipeann ar shábháil (diosca lán, gan cead scríofa), feiceann tú teachtaireacht shoiléir – ní thaispeántar mar shábháilte riamh é.

## Cad a théann cá háit

- Ní labhraíonn an clár **ach** le Steam (siopa, pobal, Web API) agus – má úsáideann tú é – IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder agus GitHub (seiceáil nuashonraithe).
- Má roghnaíonn tú brú do nuashonruithe (1.8.5), le ntfy.sh freisin: feiceann sé do sheoladh IP agus leagan an chláir. Ní fhaigheann sé aon rud eile ón gclár.
- Gan teiliméadracht, gan cuntas linne, gan scamall.
- Cianrialtán fóin: fón ↔ ríomhaire go díreach, criptithe.
- Cianrialtán fóin ar an mbóthar (2.1.6, ach amháin má shocraíonn tú é): téann teachtaireachtaí séalaithe trí do chuntas Cloudflare féin. Feiceann Cloudflare seoltaí idirlín, am agus méid, ach ní an t-ábhar.
- Idirlíon agus seoltaí IP (2.8.5): Fiafraíonn sé de Cloudflare cén seoladh as a dtagann an ríomhaire seo, agus sin amháin fad atá duine ag féachaint ar an bhforbhreathnú ar an ríomhaire nó ar an bhfón. Ní sheoltar aon rud eile.
- Fógraí – díreach ón aip fóin (2.3.7): Tá fógraí roghnach. Fiafraíonn an aip de do ríomhaire faoi nuacht leis féin. Ach amháin má chuireann tú eochair bhrú Apple i do bhosca poist Cloudflare féin, coinníonn an bosca poist sin seoladh brú an iPhone seo agus seachadann Apple teachtaireacht ghearr ghinearálta; níl ainmneacha cluichí inti. Is bealach eile í an aip ar leith ntfy, lena rialacha féin.
- Teachtaire (2.5.8): Séalaítear gach teachtaireacht ar an ngléas seolta agus ní osclaítear í ach ar na gléasanna glactha (HPKE le X25519 agus AES-256, sínithe le Ed25519). Ní féidir le Cloudflare í a léamh ná, idir dhá fhón, leis an ríomhaire sa lár. Feiceann an ríomhaire cé a scríobhann chuig cé agus cathain, agus thart ar cé mhéad. Ní fheiceann Cloudflare ach go bhfuil rud éigin ag dul thart.
- Socruithe an chláir ar an bhfón (2.9.8): **Ar an ríomhaire amháin fós:** táblaí, logálacha isteach, cnaipí, an dearadh agus cúpla rud a d’fhéadfadh tú a ghlasáil amach. Ní thaistealaíonn pasfhocail ná eochracha riamh, ní fheiceann an fón ach an bhfuil ceann stóráilte. Leanfaidh tuilleadh céim ar chéim.
- Teachtaire (2.9.5): Leis na socruithe céanna ar gach gléas, insíonn na gléasanna a ghlacann páirt a socruithe dá chéile, séalaithe cosúil le gach teachtaireacht. Ní ghlacann aon duine páirt gan “tá” ar an ngléas féin. Is féidir le cibé duine a ghlacann páirt socruithe a athrú do na cinn eile freisin, mar shampla cathain a scriostar seanteachtaireachtaí.
- Nuacht chuig Discord, Telegram, Home Assistant nó do sheoladh féin (2.6.0, ach amháin má shocraíonn tú é): téann an teachtaireacht ansin go díreach ó do ríomhaire. Is féidir le Discord agus Telegram í a léamh agus do sheoladh IP a fheiceáil. Is féidir ainmneacha cluichí a fhágáil ar lár.
- Cluichí saor in aisce ag Epic, GOG agus Prime Gaming (2.6.4, is féidir é a mhúchadh): léann an aip leathanaigh phoiblí Epic, GOG agus Amazon, gan logáil isteach agus gan fianáin. Feiceann na siopaí do sheoladh IP; faigheann Epic agus GOG dhá litir do thíre freisin.
- Steam Replay (2.6.8, is féidir é a mhúchadh): nuair a osclaíonn tú athbhreithniú na bliana, iarrann an aip do Replay ar Steam, le do logáil isteach Steam nó d’eochair Web API. Ní théann an t-iarratas ach chuig Steam, agus ní shábháiltear aon chuid den fhreagra.
- Cló a lódáil (3.6.1): ní fhaigheann an clár an comhad ó Google (fonts.gstatic.com, agus fonts.google.com má bhog sé) ach nuair a bhrúnn tú “Lódáil”. Feiceann Google do sheoladh IP ansin agus cén cló atá ann. Gan an cliceáil sin ní fhiafraítear d’aon duine.

## Rúin

- **Pasfhocal Steam:** ní theastaíonn sé riamh, ní stóráiltear riamh é.
- **Gach rún eile** (eochair API, péireáil fóin, eochair AI, eochair IsThereAnyDeal/SteamGridDB, logáil isteach Steam i gcuimhne): in `config.json`, criptithe le AES-256-GCM (`sia1:…`). Tá an mháistireochair i gcófra an chórais (DPAPI Windows, keychain macOS, Secret Service Linux) nó, gan ceann, i gcomhad eochrach nach féidir ach leatsa a léamh (`master_key.json`). Folaíonn an loga eochracha, fianáin agus cóid go huathoibríoch.
- **Ríomhaire nó cuntas nua (1.3.6):** *Socruithe → Criptiú & aistriú → Cruthaigh pacáiste aistrithe*, roghnaigh pasfhocal, cóipeáil an fillteán sonraí agus an pacáiste, ansin *Iompórtáil pacáiste aistrithe* ar an ríomhaire nua.
- Ná roinn `config.json` ná seatanna scáileáin de na socruithe.

## Scrios gach rud

Díshuiteáil an clár, ansin scrios `Documents/Steam Idle Automation` agus fillteán na máistireochrach: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (móide an iontráil keychain `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Féachaint isteach in steam_cache.db (1.3.1)

Is gnáthchomhad SQLite é `steam_cache.db`, mar sin is féidir le breathnóir SQLite ar bith é a oscailt. Oibríonn [DB Browser for SQLite](https://sqlitebrowser.org), atá saor in aisce, go maith:

1. Suiteáil DB Browser for SQLite agus roghnaigh *File → Open Database Read Only…*, ansin roghnaigh `steam_cache.db` i bhfillteán do thaisce (*Socruithe → Fillteán na taisce → Oscail*). Tá léamh amháin sábháilte fad atá an aip ag rith.
2. Cluaisín *Browse Data*, tábla `docs`: is é `doc` an taisce (mar shampla `steam_catalog`), `key` an iontráil (AppID go minic), `value` an iontráil mar JSON. Clóscríobh sa ró scagaire os cionn colúin chun cuardach, mar shampla `steam_catalog` faoi `doc` agus `620` faoi `key`.
3. Taispeánann tábla `doc_info` cathain a d’athraigh gach taisce go deireanach, tábla `meta` leagan na formáide agus am na hathnuachana deireanaí de gach taisce.
4. Freagraíonn cluaisín *Execute SQL* ceisteanna, mar shampla `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Arbh fhearr leat comhad simplí amháin? Scríobhann *Socruithe → Bainistiú taisce → Easpórtáil mar JSON* an taisce roghnaithe go `<cache folder>\export\<cache>.json`. Ná cuir an bunachar sonraí in eagar fad atá an aip ag rith.

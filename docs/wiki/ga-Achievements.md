# Éachtaí 🏆

> Tá éachtaí **múchta de réir réamhshocraithe**. Is fútsa atá sé iad a dhíghlasáil – measann go leor imreoirí gur caimiléireacht é ina bpróifíl féin, agus freagraíonn roinnt cluichí dó.

## Móid

- **Éachtaí amháin:** téann an clár trí chluichí a bhfuil éachtaí acu agus díghlasálann sé iad, gan am imeartha a idláil (seisiún 5 shoicind in aghaidh an chluiche).
- **Amharc éachtaí in aghaidh an chluiche** (0.6.7): deaschliceáil cluiche › taispeánann *Éachtaí …* gach éacht lena ráta díghlasála. Díghlasáil nó **glasáil arís** éachtaí aonair.
- **Díghlasáil nádúrtha** (0.6.8): na héachtaí is coitianta ar dtús (de réir ráta díghlasála domhanda) le sos randamach eatarthu – breathnaíonn sé cosúil le fíorimirt in ionad 50 trófaí in aon soicind amháin.

## Socruithe

| Socrú | Brí |
|---|---|
| Cluichí ag an am céanna (`achievements_max_parallel`) | ar leith ón am imeartha, réamhshocrú 1 |
| Uasmhéid in aghaidh an chluiche (`achievements_max`) | `0` = gach ceann |
| Sos eatarthu (`achievements_delay_seconds`) | soicindí idir dhá éacht |
| Randamach suas go dtí (`achievements_delay_max_seconds`) | le díghlasáil nádúrtha: sos randamach idir an dá luach |
| Ord nádúrtha (`achievements_natural`) | cinn choitianta ar dtús |
| Ord (`achievements_order`) | dul chun cinn, is mó/is lú éachtaí, is mó oscailte, ainm, randamach |

## Luas díghlasála cosúil le himirt iomlán (1.5.4)

Don mhód éachtaí: leanann ord agus sosanna fíorimirt iomlán in ionad líon seasta soicindí. Fanann gach cluiche oscailte ar feadh a ama iomláin agus coinníonn sé a shliotán. Ceaptha d’éachtaí aonimreora ar do chuntas féin; tá an liosta eisiachta (cluichí ilimreora agus frithchaimiléireachta) fós i bhfeidhm.

- **Ord agus sosanna ó na rátaí díghlasála domhanda:** éachtaí coitianta ar dtús, agus dá annaimhe an chéad cheann eile, is ea is faide an sos. Socraíonn tú na huaireanta in aghaidh an chluiche nó na nóiméid mheánacha in aghaidh an éachta.
- **Nó cosúil le próifíl phoiblí cara:** an t-ord agus na sosanna céanna is atá in amanna díghlasála an chara, níos tapúla más mian leat. Leanann éachtaí nach bhfuil ag an gcara agus cluichí nach dtaispeánann an phróifíl na rátaí domhanda nó fanann siad faoi ghlas – do rogha féin.
- **Múchta de réir réamhshocraithe, gach luach inchoigeartaithe:** grúpa socruithe nua *Luas díghlasála (cosúil le himirt iomlán)* le hathrú randamach, an sos is giorra agus is faide agus réamhamharc beo (`ach_pace_*` in `config.json`). Tá an liosta eisiachta i bhfeidhm fós, leanann rith a stopadh ar aghaidh níos déanaí, agus taispeánann Steam an fíordháta díghlasála mar is gnách.

## Luas díghlasála de réir fíorphróifílí (2.5.4)

- **Roinnt próifílí:** is féidir le suas le cúig phróifíl phoiblí a bheith ina dteimpléad. Glacann an aip an chéad cheann a oireann nó an ceann leis an líon is mó éachtaí. Téann sí thar phróifílí atá príobháideach, a bhfuil róbheagán amanna díghlasála acu nó a fuair an chuid is mó d’éachtaí ag an nóiméad céanna.
- **Oireann sé do do chuid ama:** glac ord agus sosanna nó an t-ord amháin, agus sín nó crap an teimpléad iomlán go dtí na huaireanta is mian leat. Is féidir éachtaí atá ar iarraidh ón bpróifíl a chur eatarthu, san áit a n-oireann a ráta domhanda. Ar iarratas ní dhíghlasáiltear aon rud san oíche.
- **Réamhamharc in aghaidh an chluiche:** taispeánann “Teimpléad luais” in éachtaí cluiche ord, sos agus an t-am a bhfuiltear ag súil leis sula dtarlaíonn aon rud. Is féidir le gach cluiche a phróifíl féin a bheith aige.
- **Beagán a choinnítear:** ainmneacha na n-éachtaí agus na soicindí eatarthu amháin, gan ainm, gan SteamID, gan dáta. Leanann cluiche ar sos leis an teimpléad céanna, as líne féin (30 lá, inchoigeartaithe, inscriosta ar leathanach na taisce).

## 100 % caillte: cluichí críochnaithe a fuair éachtaí nua (3.2.0)

Cuireann forbróir éachtaí le cluiche a chríochnaigh tú i bhfad ó shin, agus titeann an cluiche go ciúin faoi bhun 100%. Cuimhníonn an clár ar do chluichí foirfe, cuireann sé i gcomparáid le Steam iad agus insíonn sé duit nuair a tharlaíonn sé sin. Le heochair Web API fiafraítear de Steam féin; gan cheann ní léitear ach comhaid an chliaint Steam ar an ríomhaire seo, mar sin feictear roinnt athruithe go déanach.

- **Coinníonn an clár súil ar do chluichí foirfe:** nuair a chuireann forbróir éachtaí le cluiche a chríochnaigh tú i bhfad ó shin, nó nuair a athshocraíonn sé cuid acu, titeann an cluiche go ciúin faoi bhun 100 %. Anois faigheann tú teachtaireacht, agus taispeánann liosta cén cluiche a bhí ann, cathain a tharla sé agus cé mhéad éacht atá ar iarraidh.
- **Ar ais go 100 %:** roghnaíonn tú an dtógann an mód éachtaí cluichí den sórt sin láithreach, an bhfanann sé cúpla lá nó an bhfágann sé agatsa iad. Tugann cnaipe sa liosta cluiche amháin nó iad go léir ar láimh, tar éis ceiste.
- **Deisithe:** níor fhéach an mód éachtaí riamh arís ar chluiche a críochnaíodh uair amháin, mar sin d’fhan éachtaí níos déanaí faoi ghlas go deo.
- **Gach rud inchoigeartaithe:** cé chomh minic a fhéachann sé, cad a thuairiscítear agus ó cé mhéad éacht nua ar aghaidh, cluichí teaghlaigh Steam, teachtaireachtaí ar an ríomhaire agus ar an bhfón.
- **Android agus iPhone:** an liosta céanna leis na cnaipí céanna, ar an leathanach Éachtaí agus ar an gcéad leathanach a luaithe atá cluiche oscailte.

## 100 % is tapúla, cuardach treoracha agus éachtaí thar am (1.6.5)

- **Cén cluiche atá beagnach déanta?** Rangaíonn *100% is tapúla …* san fhorbhreathnú agus sna staitisticí do chluichí neamhchríochnaithe de réir a bhfuil fós sa bhealach, ó rátaí díghlasála domhanda na n-éachtaí a theastaíonn uait fós. Is líon pointí é iarracht chun cluichí a chur i gcomparáid, ní líon uaireanta.
- **Treoir do gach éacht:** osclaíonn *Cuardaigh treoir* cuardach don éacht beacht seo, ar Steam, Google, DuckDuckGo, Bing, YouTube nó ar sheoladh de do chuid féin.
- **Éachtaí le himeacht ama:** taispeánann barrachairt sna staitisticí do dhíghlasálacha in aghaidh an lae, na seachtaine, na míosa nó na bliana, leis an lá is fearr agus laethanta as a chéile. Le heochair API tagann na hamanna ó Steam, gan ceann ó chomhaid an chliaint Steam ar an ríomhaire seo. Tá gach rogha sna socruithe (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Liostaí

Cluaisíní **Gach ceann / Oscailte / Déanta / Seiceáilte / Scipeáilte**. Is cluichí iad *Seiceáilte* nárbh fhéidir aon rud a dhíghlasáil iontu (m.sh. éachtaí atá cosanta ag freastalaí).

- **Triail eile ar chinn chosanta:** tá cnaipe nua *🔁 Retry protected (n)* ag cluaisíní na nÉachtaí, cosúil le *Retry skipped* i bPacáistí saor in aisce. Cuireann sé gach teideal ó *Seiceáilte* ar ais go *Oscailte*, agus seiceálann an chéad rith eile Éachtaí arís é in aghaidh liosta reatha Steam. Ní féidir éachtaí a mharcálann Steam mar chosanta (freastalaí amháin) a dhíghlasáil le huirlis ar bith fós – cabhraíonn triail eile nuair a nuashonraíodh cluiche nó nuair a theip ar rud éigin roimhe. (0.9.4) Ó 0.9.6 ní thaispeántar an cnaipe *🔁 Bain triail eile as ▾* ach ar an gcluaisín *Seiceáilte*, scartha ón gcuid eile agus gan uimhir; tairgeann a roghchlár gach teideal cosanta, agus baintear triail eile as teideal aonair le deaschliceáil.
- **Gan cheadúnas:** Tar éis deireadh seachtaine saor in aisce, aisíocaíochta nó iasachta fanann an cluiche sa liosta, ach ní thosaíonn Steam é a thuilleadh. Comhairtear cluichí den sórt sin mar sheiceáilte in ionad teip i ngach rith, agus tagann siad ar ais leo féin a luaithe is leat iad. (1.7.5)
- **Bogann an rith ar aghaidh:** Ní dhíghlasálann Steam éachtaí DLC nach bhfuil ar do chuntas, agus bhuail an clár cnag ar gach ceann acu mar sin féin. Anois fiafraíonn sé de Steam ar dtús, fágann sé ar lár iad, ticeálann sé an cluiche a luaithe atá gach rud eile déanta agus tugann sé a áit don chéad cheann eile. Fágtar éachtaí a chuir an forbróir sa chartlann ar lár freisin. (2.4.5)
- **“DLCanna ar iarraidh”:** Taispeánann cnaipe os cionn liosta na n-éachtaí gach DLC den sórt sin lena chluiche, líon na n-éachtaí agus an praghas. Osclaítear ceann saor in aisce i Steam le cliceáil amháin; ní cheannaíonn ná ní chuireann an clár aon rud leis riamh uaidh féin. (2.4.5)
- **Tagann sé ar ais leis féin:** A luaithe atá an DLC ar an gcuntas, 10 nóiméad tar éis duit é a oscailt i Steam, nó tar éis 7 lá, bíonn an cluiche oscailte arís. Is féidir é seo go léir a choigeartú nó a mhúchadh. (2.4.5)
- **Gan sos tar éis diúltaithe:** Má dhiúltaíonn Steam d’éacht, ní fhanann an clár roimh an gcéad cheann eile a thuilleadh. (2.4.5)
- **Uimhreacha rónna:** taispeánann an uimhir ar an taobh clé ar fad an áit sa liosta mar a thaispeántar faoi láthair é. Níl inti ach treoir agus tú ag scrollú agus ní shórtálann sí aon rud; tagann an t-ord ón roghchlár. Is féidir í a mhúchadh sna socruithe. (1.7.6)

## Éachtaí cosanta

Coinníonn roinnt cluichí éachtaí ar a bhfreastalaithe. Léann an clár scéimre Steam (`appcache/stats/UserGameStatsSchema_<id>.bin`) agus scipeálann sé iad in ionad triail a bhaint astu arís agus arís eile. Scipeáiltear cluichí a dhiúltaíonn Steam (m.sh. earráid túsaithe) don rith reatha.

## Líonta roimh ré

Le heochair API feiceann tú *díghlasáilte / iomlán* do gach cluiche ag an am céanna, agus scipeáiltear cluichí ag 100 % go huathoibríoch. Gan eochair ní thaispeánann líonta ach cluichí atá i dtaisce Steam cheana.

**Dhá líon éachtaí** (1.0.9): comhaireann *Leabharlann iomlán* gach éacht de gach cluiche is leat. Fágann *Mar phróifíl Steam* cluichí atá marcáilte “Steam is learning about this game” sa siopa ar lár – ní chomhaireann Steam iad sin i dtaispeántas éachtaí na próifíle ná sna cluichí críochnaithe. Cas gach ceann acu air nó múch é sna Socruithe in aice le *Díghlasáil go nádúrtha*. Léann an chéad sheiceáil leathanach siopa amháin gach 2 shoicind agus cuimhnítear air ansin (`profile_features_cache.json`). Ní féidir cluichí nach bhfuil leathanach siopa acu a thuilleadh a sheiceáil agus comhairtear iad. Ó 1.1.3 taispeánann na socruithe cé chomh fada is atá an tseiceáil seo (*x as y cluiche seiceáilte*), agus scriosann *Tosaigh an tseiceáil arís …* an taisce go hiomlán agus seiceálann sé gach cluiche arís. Ó 1.1.3 léitear leathanach siopa gach cluiche; ní chruthaíonn “níos mó ná 100 éacht” ná cártaí trádála go gcomhairtear cluiche.

**Catalóg iomlán Steam** (1.1.9): agus *Cuir catalóg iomlán Steam sa taisce* air, ní hamháin do leabharlann a sheiceálann an aip ach gach aip ar Steam – do chluichí féin ar dtús, ansin an chuid eile. Bíonn cluichí nua ar eolas cheana ansin nuair a thagann siad. Ní fhiafraíonn *Nuashonraigh an chatalóg* ach faoi aipeanna nua agus athraithe (uair sa lá leis féin freisin), scriosann *Atóg an chatalóg …* `steam_catalog.json` agus `profile_features_cache.json` agus tosaíonn sé ó nialas. Tógann an chéad rith iomlán thart ar dhá lá sa chúlra. Teastaíonn d’eochair Web API agus SteamID64.

**Gach rud sa chatalóg** (1.2.0): coinníonn an chatalóg sonraí siopa gach aipe freisin – cineál (cluiche, taispeántas, DLC, mod, bogearra, fuaimrian …), praghas, lascaine agus cibé an bhfuil éachtaí nó cártaí trádála aici. Ní fhiafraítear faoi líonta éachtaí agus faoi sheiceáil phróifíl Steam ach d’aipeanna a bhfuil éachtaí acu. Taispeánann *Staitisticí na catalóige …* na hiomláin.

**Clúdaíonn seiceáil phróifíl Steam an chatalóg iomlán arís (líonta ar dtús, moillíonn 429)** (1.2.8): seiceáiltear cluichí a mharcálann an siopa le *Steam Achievements* fiú fad atá a líon beacht anaithnid fós, agus tógann an tseiceáil an chatalóg iomlán isteach a luaithe atá na líonta ann in ionad fanacht le sonraí an tsiopa.

**Acmhainneacht éachtaí** (1.2.0): taispeánann cluaisín na nÉachtaí anois freisin cé mhéad éacht a d’fhéadfadh a bheith agat dá mbeadh gach pacáiste saor in aisce fuascailte agus gach éacht ann díghlasáilte (*Acmhainneacht …*: d’éachtaí, na pacáistí saor in aisce nach leat fós, a n-éachtaí, an t-iomlán, a bhfuil fós oscailte agus na pacáistí saor in aisce leis an líon is mó éachtaí). Comhairtear aipeanna is leat cheana uair amháin.

**Tábla: cad is féidir ar Steam ar fad** (2.2.1): **Gach rud ar an gcéad amharc:** tá trí ró i dtábla beag i gcluaisín na nÉachtaí: *Leabharlann*, *Le gach pacáiste saor in aisce* agus *Gach cluiche ar Steam*. Taispeánann gach ceann na cluichí, a n-éachtaí, a bhfuil agat cheana, agus faoi *Comhaireann Steam* an chuid a fheictear ar do phróifíl. Tá an ró os a chionn i ngach ró. **Gan uimhreacha cumtha:** teastaíonn an chatalóg Steam sa taisce don ró deireanach; go dtí sin deir sé amhlaidh in ionad nialas a thaispeáint. Fad atá cluichí gan seiceáil, ciallaíonn *≥* “ar a laghad”. Fágtar cluichí nach ndíoltar a thuilleadh ar lár, agus deir nóta cé mhéad éacht é sin. **Inchoigeartaithe:** filleann an cnaipe *Tábla* ar shiúl é, agus is féidir colúin, cluichí nach ndíoltar a thuilleadh agus taispeántais a athrú sna socruithe. I bhfuinneog íseal tagann an liosta ar dtús, taispeánann cliceáil ar an gcnaipe an tábla ar aon nós.

## Eagarthóir staitisticí & éachtaí (1.3.7)

Deaschliceáil cluiche → osclaíonn *Cuir staitisticí in eagar (athraigh luachanna) …* gach staitistic den chluiche: ainm, luach reatha, réamhshocrú agus na teorainneacha a shocraíonn an cluiche. Tapáil ró, clóscríobh luach nua (oibríonn `1 000`, `1,5` agus `1.5` go léir) agus brúigh *Sábháil*. Sula dtéann aon rud chuig Steam seiceálann an clár rialacha an chluiche: cuirtear bac ar luach faoin íosmhéid, os cionn na huasmhéide nó níos ísle ná roimhe do staitistic nach féidir léi ach méadú; taispeánann léim níos mó ná mar a cheadaíonn an cluiche in aghaidh an tsábhála nó athrú an-mhór rabhadh. Marcálann 🔒 staitisticí cosanta (ní féidir ach le freastalaí an chluiche iad a athrú), ⌀ meánrátaí (léamh amháin).

Roimh gach sábháil téann na seanluachanna go `stats_backups/<AppID>/` san fhillteán sonraí; cuireann *Cúltaca …* ar ais iad. Athshocraíonn *Athshocraigh gach rud …* (cas air é sna socruithe ar dtús) gach staitistic, agus gach éacht freisin más mian leat – ní féidir le Steam é sin a chealú. Tá gach rogha in *Socruithe → Eagarthóir staitisticí & éachtaí*; féach an [tagairt socruithe](ga-Settings-Reference).

## Tacair éachtaí le spriocanna (2.5.9)

- **Cluaisín “Tacair”:** deaschliceáil cluiche → éachtaí → “Tacair”. Faigheann gach nuashonrú, DLC nó aicme a liostaíonn Steam mar thacar a ró féin le barra, a bhfuil fós le déanamh agus a bhfuil as a bhealach.
- **Sprioc in aghaidh an tacair:** 50%, uimhir shimplí nó 0 chun tacar a fhágáil ina aonar. Díghlasálann an díghlasáil go dtí an sprioc an méid sin go díreach, na cinn is coitianta ar dtús de réir réamhshocraithe.
- **Cloíonn an rith leis:** nuair atá gach tacar ag a sprioc, cuirtear tic leis an gcluiche agus téann a áit chuig an gcéad cheann eile. Osclaíonn sprioc nua arís é.
- **De láimh freisin:** marcáiltear éachtaí DLC atá ar iarraidh agus cinn chartlannaithe le 🧩 agus fágtar ar lár iad nuair a dhíghlasálann tú iad féin, mar a rinne an rith cheana.
- **Toradh macánta:** féachann an clár arís tar éis sábhála agus deir sé cé mhéad ceann a d’fhág Steam ar lár, ar dhiúltaigh sé dó nó a thóg sé ar ais.

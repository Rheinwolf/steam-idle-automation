# Chun tosú

## An chéad tosú i 4 chéim

1. **Tosaigh Steam** agus logáil isteach.
2. **Tosaigh Steam Idle Automation.** Aimsítear do chuntas go huathoibríoch (`loginusers.vdf`) agus lódáiltear do leabharlann ó thaisce logánta Steam – níl eochair API de dhíth.
3. **Tástáil:** cliceáil **Tástáil (2 nóim)**. I do liosta cairde Steam ba chóir duit “Playing Spacewar” a fheiceáil anois (AppID 480, cluiche tástála saor in aisce Valve). Má fheiceann, oibríonn gach rud.
4. **Tosaigh:** roghnaigh ⏱ **Am imeartha** nó 🏆 **Éachtaí** agus cliceáil **▶ Tosaigh**.

Is féidir leat an fhuinneog a dhúnadh am ar bith. Stopann cluichí atá ag rith go glan, agus leanann an chéad tosú eile ar aghaidh ón áit ar stop tú.

## Cúntóir socraithe: céim ar chéim trí na socruithe is tábhachtaí (2.9.1)

- **Ag an gcéad tosú** cuireann sé ceist amháin ag an am, i naoi gcéim ghearra: teanga, cuntas Steam, am imeartha, cuma, fón, AI, pictiúir agus cad a dhéanann dúnadh na fuinneoige. Tá moltaí maithe roghnaithe cheana nó marcáilte “molta”.
- **Níl aon rud éigeantach:** dúnann “Scipeáil” é am ar bith, agus is féidir gach rud a athrú níos déanaí sna socruithe. Ní chuirtear isteach orthu siúd a úsáideann an clár cheana. Aimsíonn tú arís é am ar bith sna socruithe faoi “Ginearálta”.

## Na cluaisíní

| Cluaisín | Cad atá ann |
|---|---|
| 📊 Forbhreathnú | na liostaí don Am imeartha agus do na hÉachtaí, dul chun cinn, am fágtha, tosú/stopadh |
| 🎁 Pacáistí saor in aisce | cuardaigh agus éiligh pacáistí saor in aisce, liosta mianta, eochracha |
| ⚙ Socruithe | gach rud inchoigeartaithe, móide uirlisí (sábhálacha, spás diosca, bailiúcháin …) |
| 📜 Loga | cad atá á dhéanamh ag an gclár faoi láthair, comhad loga, teorainneacha an loga |

## Le heochair API nó gan í?

| | gan eochair (logánta) | le heochair *(molta)* |
|---|---|---|
| Setup | dada | eochair saor in aisce, 1 nóiméad |
| Próifíl phríobháideach | oibríonn | Caithfidh *Game details* a bheith poiblí |
| Amanna imeartha | na cinn atá sioncronaithe ar an ríomhaire seo | amanna imeartha cruinne ón scamall ó gach ríomhaire |
| Líon na n-éachtaí | cluichí atá i dtaisce Steam amháin | gach cluiche, láithreach |
| Idláil / díghlasáil | mar an gcéanna | mar an gcéanna |

**Eochair a fháil:** oscail <https://steamcommunity.com/dev/apikey>, logáil isteach, clóscríobh `localhost` mar fhearann, cuir tic sa bhosca, cliceáil **Register**. Cóipeáil an eochair 32 carachtar isteach in *Socruithe → Eochair API*, cliceáil **Sábháil**. Líontar do SteamID64 17 ndigit isteach leis féin.

> 🔐 Caith leis an eochair mar a chaithfeá le pasfhocal: ná postáil riamh i gcomhrá ná i seat scáileáin í.

## Socruithe maithe chun tosú

- **Sprioc-am imeartha:** cé mhéad uair ba chóir do gach cluiche a shroicheadh (m.sh. 26). Scipeáiltear cluichí atá os a chionn cheana.
- **Cluichí ag an am céanna:** suas le 30 (ceadaíonn Steam 32 in aghaidh an chuntais; coinníonn an clár 2 shaor duitse).
- **Liosta eisiachta:** fág na cluichí frith-chaimiléireachta ann.

Sonraí do gach réimse: [Tagairt socruithe](ga-Settings-Reference).

## Snaidhm bheo ar an bhforbhreathnú (4.0.0)

- **Insíonn amharc amháin cad atá ag rith:** is ponc solais é gach cluiche atá ag rith, a thaistealaíonn feadh na sreang cruach, oráiste ar son uaireanta agus gorm ar son éachtaí. Bíonn ponc glas ar an mbealach fad atá pacáistí saor in aisce á gcur leis. Fad a ritheann rud ar bith, luascann an tsnaidhm féin sa spás; nuair nach bhfuil aon rud ag rith seasann sí socair mar chruach fhuar agus ní úsáideann sí aon chumhacht ríomhaireachta.
- **Nuacht mar sholas:** cuireann gach éacht nua fáinne gorm solais uair amháin tríd an tsnaidhm ar fad, gach pacáiste nua saor in aisce ceann glas.
- **Do rogha féin:** sna socruithe faoi “Dearadh” is féidir leis an tsnaidhm bogadh, seasamh socair nó a bheith múchta. I bhfuinneog bheag bogann sí isteach sa tíl “Ag rith anois”, mar sin ní chailleann an liosta aon ró.

## Ritheann an fhuinneog nua go mín (2.0.7)

- **Dearaí agus leathanaigh:** ní reonn dearadh nua an fhuinneog a thuilleadh. Athraíonn a bhfeiceann tú láithreach, leanann an chuid eile. Osclaíonn leathanaigh agus roghchláir gan bheochan mhall, agus tógtar grúpaí móra socruithe de réir a chéile.
- **Solas reatha:** sleamhnaíonn cóiméad mall go cothrom anois in ionad gluaiseacht ina gheiteanna.
- **Liostaí:** tá gach cluiche atá ag rith glas. Glanann cliceáil ar spás folamh an marc, agus fanann an marc ar a chluiche nuair a éiríonn an liosta níos giorra nó níos faide. Osclaíonn Enter an cluiche marcáilte, deir roghchlár an chluiche nuair atá ceadúnas ar iarraidh, agus deimhnítear cóipeáil AppID.

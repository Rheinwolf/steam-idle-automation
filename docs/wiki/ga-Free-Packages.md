# Pacáistí saor in aisce 🎁

Tugann Steam cluichí, DLCanna agus uirlisí amach saor in aisce go rialta (“ceadúnais saor in aisce”). Aimsíonn an clár iad agus cuireann sé le do chuntas iad – cosúil le bailitheoir a shiúlann tríd an siopa agus a phiocann suas gach sampla saor in aisce.

## Logáil isteach

Teastaíonn logáil isteach i siopa Steam don éileamh (fianáin `sessionid` + `steamLoginSecure`).

1. Cluaisín 🎁 → **🌐 Logáil isteach Steam**. Osclaíonn fuinneog bheag bhrabhsálaí (Edge/Chrome/Brave).
2. Logáil isteach mar is gnách (Steam Guard san áireamh). Dúnann an fhuinneog léi féin.
3. Stóráiltear na fianáin in `config.json`, criptithe le AES-256-GCM ar gach córas (ó 1.3.6; roimhe sin choinnigh Windows iad sa Credential Manager), riamh i ngnáth-théacs. Athnuann *Remember me* iad gach 24 uair an chloig sa chúlra.
4. **Ó 1.2.7** maireann an logáil isteach trí nuashonruithe agus atosuithe freisin: nuair a thosaíonn an clár gan fianáin, léann sé ón Mionbhrabhsálaí iad sa chúlra (coinníonn seisean a logáil isteach Steam féin). Comhairtear dúnadh fhuinneog na logála isteach mar *cealaithe*.
5. **Athnuaite in am:** suas le trí uair an chloig sula ritheann logáil isteach Steam amach, faigheann an clár ceann úr sa chúlra, gan cur isteach ar Phacáistí saor in aisce. Chuige seo, cuir tic le *Remember me* uair amháin nuair a logálann tú isteach. Dúntar fuinneog bheag an bhrabhsálaí i gceart anois, mar sin coinnítear an logáil isteach i ndáiríre. **Ní fhanann ach Pacáistí saor in aisce:** má chaithfidh tú logáil isteach arís, leanann am imeartha agus éachtaí ag rith. Tar éis na logála isteach leanann Pacáistí saor in aisce leis an bpacáiste céanna. Ní chuireann aon teachtaireacht moill ar an gclár iomlán a thuilleadh. (2.0.0)

## Cuardach agus scagairí

- Cineálacha: cluichí, taispeántais (múchta de réir réamhshocraithe), DLC, bogearraí, fuaimrianta, modanna.
- Cinn le héachtaí amháin (air), cinn le cártaí trádála amháin, téarma cuardaigh.
- **Bronntanais amháin** (`free_only_promos`): tairiscintí ama theoranta -100 % amháin, gan free-to-play.
- **An liosta mianta amháin**, scipeáil aipeanna a dhéantar neamhaird díobh, scipeáil a bhfuil agat cheana.
- Greamaigh liosta SubIDanna ó **SteamDB**.

### Mionscagaire do Phacáistí saor in aisce (1.5.1)

- **Scag de réir rátála, clibeanna agus teanga:** is féidir Pacáistí saor in aisce a chúngú de réir rátáil íosta (sciar na léirmheasanna dearfacha, líon íosta léirmheasanna), clibeanna atá uait agus nach bhfuil uait, agus teangacha, más mian leat le fuaim iomlán amháin. Do DLC agus taispeántais gan a léirmheasanna féin, comhairtear rátáil an bhunchluiche. Ní chaitear aon rud amach: scaoil an scagaire agus tá na teidil ar ais láithreach.
- **Is cineál ar leith iad tástálacha imeartha:** múchta de réir réamhshocraithe. Glactar páirt i dtástálacha oscailte go díreach, agus ní iarrtar cinn dúnta ach má cheadaíonn tú é. Ní chomhairtear iad i dteorainn gníomhachtaithe Steam.
- **Téann éileamh ar sos fad a imríonn tú:** nuair a ritheann cluiche nár thosaigh an clár, fanann an t-éileamh agus leanann sé ar aghaidh nuair a dhúnann tú é, más mian leat tar éis roinnt nóiméad breise amháin. Air de réir réamhshocraithe.
- **Tar éis an nuashonraithe:** fiafraíonn an chatalóg de Steam uair amháin faoi theangacha na dteideal go léir (thart ar 25 nóiméad sa chúlra). Tá gach rogha in `config.json` (`free_*`).

### Pacáistí nua saor in aisce beo ó Steam (1.8.4)

- **Nóiméid in ionad an chéad chuardaigh eile:** coinníonn Steam liosta poiblí de gach rud a athraíonn ina shiopa. Léann an clár gach cúig nóiméad anois é, agus téann pacáiste nua saor in aisce go tús na ciú i bPacáistí saor in aisce, roimh na mílte atá ag fanacht cheana. Go dtí seo ní fhacthas é ach nuair a cuardaíodh an liosta iomlán arís.
- **Gan logáil isteach:** léitear an liosta gan ainm, gan do chuntas, d’ainm ná do phasfhocal. Ní theastaíonn do logáil isteach Steam ach ó éileamh, mar a bhí.
- **Saor in aisce, ach gan a bheith amuigh fós:** coinnítear pacáistí den sórt sin i gcuimhne agus cuirtear leis iad nuair a eisítear iad. Déantar ar cailleadh fad a bhí an clár dúnta a chúiteamh ag an gcéad tosú eile.
- **Fanann an chatalóg Steam úr freisin:** ainmníonn an liosta céanna gach cluiche, DLC agus taispeántas a d’athraigh díreach anois. Agus an chatalóg Steam casta air, cuardaíonn an clár sa siopa iad agus scríobhann sé na freagraí díreach isteach sa taisce: praghas, lascaine, dáta eisiúna, léirmheasanna, teidil nua. Fanann gnáthnuashonrú na catalóige air don mhéid nach gclúdaíonn liosta Steam a thuilleadh.
- **Cinneann tusa:** naoi rogha sa bhosca nua *Beo ó Steam* i bPacáistí saor in aisce: cé chomh minic, cad a théann go dtí an tús, cad a thuairiscítear, an éilítear a bhfaightear láithreach fiú nuair nach bhfuil Pacáistí saor in aisce ag rith (múchta de réir réamhshocraithe), agus cá fhad a choinnítear gach rud i gcuimhne.

### Tugann gach cluiche a DLCanna saor in aisce leis (2.4.6)

- **Cluiche ar dtús, DLCanna díreach taobh thiar de:** gach uair a chuirtear cluiche leis, fiafraíonn an clár de Steam cé acu dá DLCanna atá saor in aisce agus cuireann sé iad sa chéad áit eile sa chiú. Mar sin tá an bunchluiche ann cheana, agus ní tharlaíonn “teastaíonn an bunchluiche” dóibh a thuilleadh.
- **Cluichí atá agat cheana:** téitear tríothu sa chúlra, agus arís tar éis 14 lá. Seasann a bhfaightear sa liosta lena líon éachtaí. Fágtar aon rud a chosnaíonn airgead ar lár.
- **Saor in aisce, ach trí Steam amháin:** níl pacáiste ar an ngréasán ag roinnt DLCanna saor in aisce, mar sin ní féidir ach le Steam féin iad a chur leis. Coinníonn an liosta faoi *scipeáilte* iad, osclaíonn deaschliceáil in Steam iad, agus ar iarratas déanann an clár é sin leis féin.
- **Do rogha féin:** naoi rogha sa bhosca nua *DLCanna saor in aisce do chluichí*: cé na cluichí, cad a théann chun tosaigh, cad a chuirtear leis gan *Tosaigh*, teachtaireachtaí, agus cé chomh minic a fhéachtar arís.

### “19 nár lódáladh fós”, cé go raibh gach rud ann (2.4.7)

- **Comhairthe i gceart:** bhí pacáistí ón sruth beo agus DLCanna saor in aisce sa liosta, ach ní san uimhir *Lódáilte*. Mar sin d’iarr an leathanach pacáistí nach bhféadfadh cliceáil ar bith a lódáil. Anois comhairtear gach rud sa liosta, agus níl aon rud ar iarraidh ach fad atá an cuardach neamhchríochnaithe i ndáiríre.
- **Freagraíonn an cnaipe a lódálann gach rud:** fad a bhí pacáistí á gcur leis nó an clár ag fanacht le Steam, níor thaispeáin cliceáil air aon rud ar chor ar bith. Anois insíonn teachtaireacht ghearr an toradh.

### Sheas an fhuinneog ina stad cé nach raibh gnóthach ach an cúlra (2.5.3)

- **Pacáistí saor in aisce:** léigh an leathanach liosta fada pacáistí Steam arís agus arís eile san fhuinneog féin. Tarlaíonn sé seo sa chúlra anois, agus nuair a d’athraigh Steam an liosta amháin.
- **Fardal agus staitisticí:** oibrítear praghsanna tar éis táillí amach uair amháin in aghaidh an phraghais in ionad uair amháin in aghaidh na líne. Comhairtear na staitisticí in aice leis an bhfuinneog.
- **Ní chailltear cluiche ar bith le linn nuashonraithe:** má d’fholmhaigh Windows nó uirlis ghlantacháin an fillteán sealadach, níorbh fhéidir cluichí aonair a thabhairt ar láimh don leagan nua. Ní dhéantar anois ach an fillteán a chruthú arís.
- **Ainmníonn an loga an ciontóir:** mura bhfreagraíonn an fhuinneog ar feadh níos mó ná 1.5 soicind, déanann an loga nóta freisin cén chuid eile den chlár a bhí gnóthach.

## Seiceálacha roimh an éileamh (0.6.2)

Fiafraíonn an clár de Steam cad atá agat cheana, cad atá ar do liosta mianta agus ar do liosta neamhairde, agus scipeálann sé pacáistí a dhiúltódh Steam ar aon nós (DLC gan an bunchluiche, gan leathanach siopa). Sábhálann sé sin am agus gníomhachtuithe.

**DLC, fuaimrianta agus modanna (0.9.2):** tagann an bunchluiche ó shonraí siopa Steam nó, do mhodanna pobail, ón leathanach siopa. Diúltaíonn Steam do phacáiste dá leithéid gan a bhunchluiche le HTTP 500 folamh; seiceálann an clár an siopa ansin, scipeálann sé an pacáiste go buan (*teastaíonn an bunchluiche …*) agus ní chomhaireann sé é mar chomhartha de thréimhse fuaraithe.

**Ón gcatalóg** (1.2.0): agus *Cuir catalóg iomlán Steam sa taisce* air, tagann an bunchluiche agus an tseiceáil íoctha/saor in aisce ón gcatalóg ar dtús, agus cuirtear aipeanna saor in aisce ón gcatalóg nach bhfuil agat fós (0 € le pacáiste, free to play) leis an liosta.

**Pacáistí saor in aisce: bunchluichí saor in aisce, cluichí íoctha, cnaipe atriail (0.9.3):**

- **Bunchluiche saor in aisce ar dtús:** nuair a theastaíonn bunchluiche atá saor in aisce é féin ó DLC (free to play nó bronntanas -100 %), cuireann an clár an bunchluiche leis ar dtús agus ansin an DLC, in ionad an DLC a scipeáil go deo. Ní féidir roinnt cluichí free-to-play (m.sh. *Simutrans*) a chur leis ach sa chliant Steam – deir an DLC é sin ansin, agus osclaíonn an deaschliceáil fuinneog suiteála Steam don bhunchluiche (dún í, fanann an cluiche i do leabharlann).
- **Tagann scipeálacha ar ais leo féin:** filleann DLCanna atá ag fanacht le bunchluiche ar *Oscailte* a luaithe is leat an bunchluiche.
- **Ní bhaintear triail as cluichí íoctha a thuilleadh:** liostaíonn cuardach "free" Steam cluichí i ndeireadh seachtaine saor in aisce nó ar triail freisin (m.sh. *Battlefield 6* ar 17,49 €). Scipeáiltear anois iad toisc go gcosnaíonn siad airgead sula bhféachann an clár le haghaidh ceadúnais fiú.
- **Cnaipe atrialach deisithe:** osclaíonn an cnaipe do theidil scipeáilte roghchlár: gach pacáiste scipeáilte (seachas cinn is leat cheana agus cinn a scipeáladh de láimh) nó cineál amháin scipeála, gach ceann lena líon. Roimhe seo níor thóg sé ar ais ach pacáistí "diúltaithe", mar sin bhí an chuma air nach ndearna sé aon rud. Seiceáiltear scipeálacha "cosnaíonn sé airgead" arís tar éis seachtaine.

**Bain triail eile as éachtaí cosanta, fíor-athlódáil ar Phacáistí saor in aisce, aibhsiú rónna (0.9.4):**

- **Tosaíonn 🔄 Athlódáil ó nialas i ndáiríre:** fiafraíonn dialóg ghearr cad atá le glanadh: an taisce chuardaigh (liosta, iomlán, líonta éachtaí), taisce na sonraí aipe (praghsanna, bunchluichí), scipeálacha uathoibríocha (cosnaíonn sé airgead, bunchluiche ar iarraidh, gan phacáiste saor in aisce …) agus, más mian leat, do scipeálacha láimhe féin. Cuimhnítear ar an rogha. Fanann teidil a cuireadh leis cheana i gcónaí. Tosaíonn na háiritheoirí ag 0 agus fásann siad arís fad a chuardaítear an siopa iomlán. Os a choinne sin, coinníonn *⚡ Lódáil IAD UILE* gach rud agus ní dhéanann sé ach leanúint ar aghaidh ón áit ar stop an cuardach deireanach.
- **Imíonn an t-aibhsiú rónna:** baineann cliceáil áit ar bith lasmuigh de liosta (os a chionn, ar chnaipe, i liosta eile) nó ar chuid fholamh den liosta an ró aibhsithe anois. Coinníonn roghnú iontrála ó roghchlár deaschliceála é.

**Áiritheoirí le linn an chuardaigh, fuinneoga ar an monatóir ceart (0.9.7):**

- **Áiritheoirí fad a ritheann an cuardach:** taispeánann *Lódáilte / Iomlán* iomlán Steam le *~* go dtí go bhfuil gach leathanach lódáilte (ní dhéanann Steam ach é a mheas), agus ní chomhaireann *oscailte* ach teidil atá lódáilte cheana – an uimhir chéanna leis an gcluaisín *Oscailte*, m.sh. *10,530 oscailte · ~13,104 nár lódáladh fós*. Roimhe seo comhaireadh teidil nár lódáladh fós mar oscailte (23,634 in ionad 10,530). Is é atá sa líne dul chun cinn *Lódáilte: 11,600 / ~24,704*.
- **Osclaíonn fuinneoga ar an monatóir ceart:** osclaíonn fuinneoga breise (dialóg athlódála, stair, glanadh ceadúnas …) agus boscaí teachtaireachta láraithe os cionn fhuinneog an chláir, ar an monatóir céanna. Roimhe seo chuir Windows iad ag barr ar chlé ar an bpríomh-mhonatóir – agus an clár ar lánscáileán ar an dara monatóir bhí cuma clisidh air sin.

**Cúis shoiléir in ionad “no free SubID” (0.9.8):**

- **Cúiseanna soiléire in ionad “no free SubID”:** nuair nach dtairgeann leathanach siopa aon rud le cur leis, deir an liosta anois cén fáth: *cosnaíonn airgead (17,49€, -75%)* do chluichí nach bhfuil ach ar lascaine nó i ndeireadh seachtaine saor in aisce, *Early Access gan rogha ceannaigh – gan díol le himreoirí nua a thuilleadh*, *bainte ón díol*, *gan eisiúint fós (ag teacht go luath)*, *saor in aisce le himirt trí chliant Steam amháin* nó *gan rogha ceannaigh ar an leathanach siopa – díliostaithe nó gan díol i do réigiún*. Téann teidil íoctha isteach sa ghrúpa *cosnaíonn airgead* agus seiceáiltear arís iad tar éis seachtaine.
- Coinníonn iontrálacha a scipeáladh roimhe seo a seantéacs go dtí go n-úsáideann tú *Bain triail eile as cinn scipeáilte*.

**Early Access, tástálacha imeartha dúnta, is é Steam a shocraíonn an teorainn (1.0.0):**

- **Aithnítear Early Access anois:** scríobh 0.9.8 "gan SubID saor in aisce" fós do Idle Medieval Tavern. An chúis: tá riail stíle ar gach leathanach siopa Steam a luann an bosca ceannaigh, fiú nuair nach bhfuil bosca ceannaigh ar bith ar an leathanach, agus ghlac an tseiceáil leis mar cheann. Ní chomhairtear anois ach fíorbhosca ceannaigh, mar sin deir an liosta *Early Access gan rogha ceannaigh – ní dhíoltar le himreoirí nua a thuilleadh é*. Nuair nach bhfuil aon rud ar eolas ag `/api/appdetails` faoi aip (cluichí bainte den liosta), léitear an leathanach siopa féin freisin in ionad "gan leathanach siopa do do chuntas".
- **Tástálacha imeartha dúnta:** ní thairgeann Gridiron, NightSpawn agus leathanaigh chosúla ach *Request access* – deir an liosta anois *tástáil imeartha dhúnta – trí "Request access" ar an leathanach siopa amháin*.
- **Socraíonn Steam an teorainn, ní ár n-áiritheoir:** ní dhéanann an t-áiritheoir féin (thart ar 30 in aghaidh 90 nóiméad) ach teorainn Steam a thomhas; is féidir le cur leis de láimh agus leis an aip eile é a chur chun tosaigh (thaispeáin sé 32/30 cé gur oibrigh cur leis de láimh fós). Nuair a deir sé "lán", baintear triail as an gcéad phacáiste eile mar sin féin: má ghlacann Steam leis, socraíonn Steam as sin amach go dtí go dtuairiscíonn sé an teorainn é féin; ansin amháin tosaíonn an tréimhse fuaraithe.

**Ord an éilimh = ord an liosta (1.0.3):**

- **Tógtar an barr infheicthe ar dtús:** nuair a scanadh an siopa ó na cinn is nuaí agus an liosta sórtáilte de réir éachtaí, thóg an t-éilitheoir na teidil is nuaí (gan líon éachtaí ar eolas go minic, agus mar sin i bhfad síos an liosta) agus níor bhog barr an liosta riamh. Tógann sé pacáistí go díreach san ord a thaispeánann an liosta anois: seiceáiltear an teideal ag an mbarr, cuirtear leis é agus fágann sé an liosta *Oscailte*, ansin bogann an chéad cheann eile suas.

**Leathanach logála isteach agus tú logáilte isteach = teorainn ghníomhachtaithe (1.0.5):**

- **Gan "seisiún imithe in éag" bréagach a thuilleadh:** tar éis thart ar 30 éileamh i gcúpla nóiméad d’fhreagair Steam na cinn eile trína seoladh chuig a leathanach logála isteach – cé go raibh an logáil isteach féin i gceart (dúirt an tseiceáil *logáilte isteach* gach uair). Ghlac an aip leis sin mar sheisiún imithe in éag, d’athnuaigh sí arís agus arís eile é agus d’iarr sí fianáin nua sa deireadh. Anois seiceálann sí an logáil isteach: logáilte isteach, ach seolta chuig an leathanach logála isteach = teorainn gníomhachtaithe Steam, mar sin tosaíonn an ghnáth-thréimhse fuaraithe agus fágtar an seisiún ina aonar.

## Teorainn Steam

Ceadaíonn Steam thart ar **30 gníomhachtú in aghaidh 90 nóiméad** (fuinneog rollach). Comhaireann an clár féin iad (`free_window_limit` / `free_window_minutes`, inchoigeartaithe) agus fanann sé le linn na tréimhse fuaraithe (réamhshocrú 91 nóiméad) in ionad a bheith ag bualadh ar dhoras Steam gan stad.

## Earráidí mínithe

Taispeántar gach freagra ó Steam (na 84 cód toraidh ceannaigh go léir) i bhfocail shimplí, grúpáilte (teorainn, agat cheana, glas réigiúin, …). **HTTP 403 le logáil isteach bhailí** = tá bac ar an bpacáiste seo, scipeáiltear é. Má dhiúltaítear do phacáiste, is iad cinn randamacha eile a shocraíonn (`free_random_checks`, 2 de réir réamhshocraithe): má éiríonn le ceann, scipeáiltear an pacáiste diúltaithe, nó téann an clár ar sos. Deaschliceáil › *Scipeáil* / *Bain triail eile as* de láimh.

**Gan idirlíon (0.8.9):** mura féidir teacht ar Steam ar chor ar bith, ní chomhairtear é sin mar dhiúltú. Taispeánann an clár *Gan idirlíon*, fanann sé go dtí go mbíonn an nasc ar ais agus ansin baineann sé triail eile as an bpacáiste céanna. Mar sin ní chuireann briseadh tús riamh le tréimhse fuaraithe ná le scipeáil uathoibríoch.

## Éileamh amháin (ó 1.0.5)

Ní dhéanann *Tosaigh* ach pacáistí a éileamh. Agus an lúb gan deireadh (`pipeline_loop`) air, faightear na chéad phacáistí eile go huathoibríoch tar éis na tréimhse fuaraithe. Tosaítear Éachtaí agus Am imeartha ar leithligh ar a gcluaisíní féin; baineadh an seanslabhra uathoibríoch (athlódáil an leabharlann → éachtaí → am imeartha) amach in 1.0.5.

## Faireoir (0.6.9)

Seiceálann sé gach N uair an bhfuil bronntanais nua ann (`free_watch_hours`, 0 = múchta) agus éilíonn sé iad (nó ní dhéanann sé ach iad a thuairisciú).

## Glan ceadúnais saor in aisce (0.7.0)

Liostaíonn sé ceadúnais saor in aisce ar do chuntas le cineál (cluiche, taispeántas, DLC, bogearraí) agus éachtaí. Bain na cinn nach bhfuil uait (m.sh. gach taispeántas). Tá **cluichí le héachtaí cosanta** de réir réamhshocraithe.

**Cén fáth ar thaispeáin Pacáistí saor in aisce ~29,000 iontráil go tobann in ionad ~24,700?** Suas go 1.4.4 chuir catalóg iomlán Steam thart ar 4,600 cluiche fógartha ach gan eisiúint (*Coming soon*) leis a dtugann Steam saor in aisce orthu. Níor cuireadh aon taispeántas leis. Ó 1.4.5 fanann siad sa taisce agus ní thaispeántar iad ach tar éis a n-eisiúna.

## Cluichí saor in aisce i siopaí eile (2.6.4)

Féachann sé cad atá á bhronnadh ag Epic, GOG agus Prime Gaming agus insíonn sé duit é. Níl gá le logáil isteach sna siopaí seo, agus ní éilítear aon rud duit: osclaíonn an cnaipe leathanach an tsiopa, fút féin atá an chuid eile. Teastaíonn ballraíocht íoctha Amazon Prime do Prime, agus ní ainmníonn Amazon aon dáta deiridh.

- **Liosta amháin do thrí shiopa:** taispeánann *Pacáistí saor in aisce → Epic, GOG, Prime* cad atá Epic, GOG agus Prime Gaming ag tabhairt amach faoi láthair, go dtí cathain, agus cad atá fógartha. Osclaíonn cliceáil amháin an leathanach siopa.
- **Insíonn sé duit in am:** tuairiscítear cluichí nua saor in aisce ar an ríomhaire, ar an bhfón agus, más mian leat, ar Discord agus a leithéidí. Faoi “Casta” is féidir leat meabhrúchán roimh an deireadh agus cluichí fógartha a chur leis. Ní luaitear a gcuireann tú tic leis arís choíche.
- **Gan logáil isteach, gan éileamh:** ní léann an aip ach leathanaigh phoiblí na siopaí. Is ortsa a fhanann an cluiche a fháil; smaoinigh uirthi mar an cara a bhéiceann “píotsa saor in aisce” ach nach n-iompraíonn abhaile duit é.
- **Macánta faoi Prime:** ní ainmníonn Amazon ach an lá a thosaíonn cluiche, riamh an deireadh, mar sin deir an liosta “deireadh gan lua”. Teastaíonn ballraíocht íoctha Amazon Prime ó chluichí Prime.

# Cianrialtán fóin 📱

Rialaigh clár an ríomhaire ó d’fhón – gan scamall, gan chuntas. Labhraíonn an fón go díreach le do ríomhaire.

## Dhá bhealach

| | Leathanach brabhsálaí | Aip fóin |
|---|---|---|
| Suiteáil | rud ar bith – oscail an leathanach, *Cuir leis an scáileán baile* | Android `.apk` / iPhone `.ipa` ón eisiúint |
| Roinnt ríomhairí | níl | tá |
| Fógraí sa chúlra | teoranta | tá |

## Cas air é (ríomhaire)

*Socruithe → Cianrialtán fóin* (2.8.9)

**1. Cas air**

Féach ar an gclár seo agus rialaigh ó d’fhón é. Trí chéim, ansin tá tú réidh.

**2. Cá háit ar mhaith leat d’fhón a úsáid?**

- **Sa bhaile amháin:** Tá an fón agus an ríomhaire sa Wi-Fi céanna. Níl aon rud eile le socrú.
- **Sa bhaile agus ar an mbóthar:** Sa bhaile leanann gach rud ag rith thar do Wi-Fi. Ar an mbóthar, tagann do bhosca poist Cloudflare féin saor in aisce sa bhreis air sin. Ní phéireálann tú an fón ach uair amháin, agus athraíonn sé idir an dá cheann leis féin.

## Péireáil (fón)

### Sa bhaile amháin

1. Caithfidh an fón a bheith sa Wi-Fi céanna leis an ríomhaire seo.  
2. Oscail an aip fóin, tapáil “Cuir ríomhaire leis” agus scan an cód QR seo. Gan an aip: scan leis an gceamara é agus oscail an nasc sa bhrabhsálaí.  
3. Má fhiafraíonn Windows faoin mballa dóiteáin, cliceáil “Allow access”.  
Ní dhéanann tú é seo ach uair amháin in aghaidh an fhóin.  

### Sa bhaile agus ar an mbóthar

1. Oscail an aip fóin. Is cuma cá bhfuil tú, tá sonraí móibíleacha agus VPN ceart go leor.  
2. Tapáil “Cuir ríomhaire leis” agus scan an cód QR seo.  
Is leor uair amháin in aghaidh an fhóin. Ina dhiaidh sin athraíonn sé leis féin: do Wi-Fi sa bhaile, do bhosca poist ar an mbóthar.  
Ná taispeáin an cód d’aon duine eile, mar ligeann sé fón isteach.  

## Suiteáil an aip

- **Android:** íoslódáil `SteamIdleAutomation-vX.Y.Z-Android.apk`, oscail é, ceadaigh *Install unknown apps* uair amháin. Suiteáiltear nuashonruithe os cionn an tseanleagain.
- **iPhone:** íoslódáil `…-iOS-unsigned.ipa`, suiteáil le [Sideloadly](https://sideloadly.io/) agus le d’Apple ID saor in aisce é. Ligeann Apple d’aipeanna dá leithéid rith ar feadh 7 lá; athnuann Sideloadly iad fad a ritheann sé ar an ríomhaire.

## Cad is féidir leat a dhéanamh

Forbhreathnú le dul chun cinn agus am fágtha; Am imeartha, Éachtaí agus Pacáistí saor in aisce a thosú/a stopadh; liostaí le cuardach; cluichí aonair a thosú; líon na gcluichí ag an am céanna a athrú; an loga a léamh; fógraí a fháil (sprioc bainte amach, pacáistí curtha leis, rith críochnaithe). Ní thosaíonn Éachtaí ach tar éis deimhnithe ar an bhfón.

**Aláram as líne:** mura féidir teacht ar ríomhaire ar feadh 30 nóiméad (15–240, socraithe in aghaidh an ríomhaire), cuireann an fón in iúl duit uair amháin é, agus arís nuair a bhíonn sé ar ais.

## Slándáil

- **Múchta de réir réamhshocraithe.**
- Teastaíonn an cód péireála ó gach iarratas; glasálann 10 gcód mhícheart an seoladh sin ar feadh nóiméid. Dícheanglaíonn *Cód nua* gach fón.
- **Criptithe (0.7.7):** HTTPS le teastas a dhéanann an ríomhaire féin. Iompraíonn an cód QR a mhéarlorg, mar sin ní ghlacann an aip ach le *do* ríomhaire (pionnáil) – ní féidir le duine ar bith ar an Wi-Fi céanna éisteacht isteach. Ó 0.8.2 déantar an teastas leis an leabharlann chruthaithe `cryptography`/OpenSSL.
- **Teastas nua:** riamh / ag gach tosú (réamhshocrú) / gach X lá nó seachtain. Glacann fóin phéireáilte leis leo féin.
- Tugann brabhsálaí rabhadh uair amháin in aghaidh an teastais (féindéanta) – táthar ag súil leis sin.

## Fanann sé péireáilte (1.2.2)

- Stóráiltear an cód péireála, an pasfhocal péireála, eochair Steam API, eochair IsThereAnyDeal agus an eochair AI **criptithe** in `config.json` (DPAPI Windows – ní féidir ach le do chuntas Windows ar an ríomhaire seo iad a oscailt). Criptítear gnáthluachanna leaganacha níos sine ag an gcéad tosú. Tar éis atosú na haipe nó an ríomhaire ní dhéanann an fón ach ceangal arís.
- Coinníonn an aip fóin a péireálacha i stóras slán an fhóin (Keystore / Keychain).
- **Seoladh IP nua?** Fiafraíonn an aip den líonra baile cá bhfuil a ríomhaire (le ID déanta ón bpasfhocal péireála) agus glacann sí leis an seoladh nua léi féin. iPhone: níl cead ag aipeanna taobhlódáilte an cuardach seo a sheoladh – clóscríobh an seoladh nua uair amháin.

## Cóid aonuaire (1.2.2)

- Ní sheolann an aip an cód seasta a thuilleadh ach **cód aonuaire 8 ndigit** (TOTP, RFC 6238, HMAC-SHA256) a athraíonn gach 30 soicind agus a dhéantar ón bpasfhocal péireála. Is gan luach cód a ghabhann duine éigin leathnóiméad ina dhiaidh sin.
- Faigheann péireáil nua **pasfhocal 128 carachtar** randamach. Déanann *🔑 Pasfhocal do chóid aonuaire …* ceann nua nó glacann sé le do cheann féin (16–128 carachtar infheicthe). Dícheanglaíonn athrú air gach fón – scan an cód QR arís.
- D’fhéadfadh cloig an fhóin agus an ríomhaire a bheith beagán difriúil; ceartaíonn an aip é sin léi féin. Leanann an leathanach brabhsálaí ag úsáid an chóid péireála.

## Socruithe na haipe (1.2.2)

Deilbhín an ghiair san aip: **Scáileán tosaigh** – uathoibríoch (díreach chuig an ríomhaire nuair nach dtaispeántar ach ceann amháin), an forbhreathnú i gcónaí, an ríomhaire a osclaíodh go deireanach, nó ríomhaire seasta amháin. **Ríomhairí taispeánta** – folaigh ríomhairí nach n-úsáideann tú; fanann siad péireáilte.

## Aip fóin: díreach chuig an bpríomhríomhaire (2.2.4)

- **Is féidir an forbhreathnú a mhúchadh:** agus é múchta, osclaíonn an aip i gcónaí le do phríomhríomhaire agus tá an tsaighead ag barr ar chlé imithe. Tá do ríomhairí eile agus “Cuir ríomhaire leis” ansin sa chluaisín Socruithe. Aimsíonn tú é ag barr shocruithe na haipe, faoi *Scáileán tosaigh*, agus roghnaítear an príomhríomhaire ansin freisin.
- **Taispeántar an bealach:** faoi ainm an ríomhaire feiceann tú anois conas atá an fón ceangailte: líonra baile, Tailscale nó Cloudflare.

## Aip fóin: ping agus loga athruithe (2.2.6)

- **Cnaipe ping:** ar an bhforbhreathnú, faoi na cártaí. Brúigh é, fan, agus feictear na milleasoicindí don turas iomlán ón bhfón go dtí an ríomhaire agus ar ais, mar aon leis an mbealach a ghlac sé. Taispeánann tapáil ar an gcárta na tomhais dheireanacha, cad a thomhaistear agus na roghanna.
- **Loga athruithe san aip:** tapáil leagan na haipe sna socruithe: gach leagan, an ceann is nuaí ar dtús, i do theanga féin, le cuardach agus marcanna don leagan ar an bhfón agus ar an ríomhaire. Fanann cóip ar an bhfón, mar sin is féidir é a léamh gan idirlíon freisin.

## Aip fóin: stair na bpingeanna (2.3.3)

- **Coinnítear gach ping:** scríobhann an ríomhaire gach tomhas isteach ina bhunachar sonraí taisce, agus lódálann an fón an stair as sin, do lá, do sheachtain nó do gach rud. Taispeánann fón nua nó aip athshuiteáilte na seantomhais láithreach. Ar an ríomhaire is féidir leat é a mhúchadh nó a shocrú cá fhad a choinnítear pingeanna.
- **Dhá threo:** tomhaiseann an fón fón go ríomhaire, agus an ríomhaire ríomhaire go fón. Is turais fillte an dá cheann, mar bheadh dhá chlog a réitíonn go dtí an mhilleasoicind de dhíth ar am aontreo.

## Aip fóin: an loga mar mhionteirminéal (2.4.8)

- **Lódáil mar a bheadh i scannán haiceála:** oscail *Loga* agus ritheann fíorloga an ríomhaire tríd líne ar líne. Tomhaistear gach líne stádais: an bealach chuig an ríomhaire, an criptiú, cé chomh tapa a d’fhreagair an ríomhaire, agus cé mhéad de na línte atá ann, mar uimhir agus mar chéatadán.
- **Fanann sé beo:** feictear línte nua ag an mbun leo féin. Scrollaigh suas chun léamh faoi shíocháin, agus tugann tapáil amháin ar ais chuig an líne is nuaí thú. Is féidir an loga iomlán a chóipeáil. Tar éis atosú an chláir taispeánann an ríomhaire na línte deireanacha roimhe sin freisin.
- **Gan “folamh” trí bhotún a thuilleadh:** dúirt an leathanach “Tá an loga folamh” fiú nuair a bhí sé fós ag lódáil nó nuair nár fhreagair an ríomhaire. Anois deir sé cad atá ar siúl agus cén fáth. Ar an iPhone líonann an cúlra an leithead iomlán arís freisin.
- **Gach rud inchoigeartaithe:** luas (nó gan seó ar chor ar bith), uair amháin in aghaidh na cuairte nó gach uair, glas, ómra, bán nó dath na haipe, líon línte, méid cló agus timfhilleadh línte.

### Tá an loga ar an bhfón beo agus chomh fada agus is mian leat (2.7.4)

- **I bhfíor-am:** bíonn líne nua ar an bhfón an nóiméad a scríobhann an ríomhaire í, ar an mbóthar freisin trí do bhosca poist Cloudflare. Go dtí seo tháinig pacaí iomlána línte gach cúpla soicind.
- **An méid línte is mian leat:** roghnaigh 100, 200, 500, 1000, 2000, 5000 nó gach rud sa loga, ag barr leathanach an loga. Ritheann gach rud tríd, agus bíonn comhad ollmhór féin ar an scáileán go tapa.
- **An comhad loga iomlán:** taispeánann an fón anois a scríobhann an ríomhaire ina chomhad loga, ní hamháin na línte i bhfuinneog an chláir. Is féidir leat athrú ar ais, agus is féidir leat beo, gach 3, 5 nó 15 shoicind, nó de láimh amháin a roghnú.
- **Cad a theastaíonn uaidh:** ríomhaire agus aip fóin ón leagan seo ar aghaidh. Le ríomhaire níos sine lorgaíonn an leathanach línte nua gach 3 shoicind.

### Ní bhriseann an loga as a thuilleadh agus é á lódáil (2.8.3)

- **Tagann gach rud i ndáiríre:** le “Gach ceann” d’fhéadfadh an loga stopadh tar éis cúpla míle líne, mar chuir freagra caillte amháin deireadh leis an lódáil iomlán. Ar shonraí móibíleacha, trí VPN nó trí do bhosca poist Cloudflare tarlaíonn sé sin go héasca. Anois fiafraíonn an aip arís léi féin agus leanann sí ar aghaidh ag an líne chéanna go beacht, gan aon rud ar iarraidh agus gan aon rud faoi dhó.
- **Cuireann sé é féin in oiriúint don líne:** fásann na píosaí ar cheangal tapa agus crapann siad ar dhrochcheann. Má fhanann an ceangal imithe níos faide, fanann gach rud a lódáladh go dtí seo, agus leanann an loga ar aghaidh leis féin a luaithe atá sé ar ais, nó le “Lean den lódáil”. Ní gá ach don aip fóin a bheith nua chuige seo.

## Inis do do ríomhaire cad atá le déanamh: orduithe gutha san aip fóin (3.1.1)

- **Abair é nó clóscríobh é:** osclaíonn cnaipe micreafóin ar an bhforbhreathnú an leathanach. Oibríonn “Tosaigh Portal 2”, “Stop gach rud” agus “12 cluiche ag an am céanna”, agus aimsíonn an ríomhaire an cluiche fiú mura dtuigtear an t-ainm ach go leath.
- **Taispeánta ar dtús, rite ansin:** feiceann tú cad a chualathas agus cad a dhéanfadh an ríomhaire, agus is é do thapáil amháin a ritheann é. Más mian leat, ritheann sé tar éis 3 shoicind nó ní fhiafraíonn sé ach nuair nach bhfuil sé cinnte. Teastaíonn a tapáil féin i gcónaí ó dhíghlasáil éachtaí.
- **Gan seirbhís nua, gan chostais:** éisteann aithint cainte an fhóin, tuigeann do ríomhaire an abairt, i 41 theanga. Ní fhaigheann an aip Android rochtain ar an micreafón; fiafraíonn an iPhone uair amháin.
- **iPhone: le Siri agus Shortcuts freisin:** iarrann “Ordú do GAMING-PC” an abairt, deir sé arís cad a thuig sé agus ansin déanann sé é.

## Aip Android: atógtha ón mbun aníos i gcuma Pixel (2.5.0)

- **Bloic thógála Google féin:** úsáideann an aip Android an dearadh is nuaí ag Google anois, Material 3 Expressive: dathanna do pháipéir bhalla, uimhreacha móra, tonnta dul chun cinn atá ag bogadh agus fíorchlúdaigh cluichí. Tá cuma agus gluaiseacht aipeanna fóin Pixel uirthi.
- **Tá gach rud ann arís:** tháinig gach leathanach, teachtaireacht agus socrú léi, móide na huaireanta iomlána beo le dhá ionad deachúil agus tíl do na mearshocruithe. Crapann an íoslódáil ó 58 MB go faoi bhun 4 MB.
- **Péireáil uair amháin eile:** suiteáil í os cionn na seanaipe agus scan cód QR do ríomhaire arís. Meabhraíonn an aip duit é. Ní athraíonn aon rud ar an ríomhaire. Fiafraíonn Android 17 freisin an bhfuil cead ag an aip labhairt le gléasanna i do líonra baile.
- **Dhá fhíoraip:** tá an dá aip fóin scríofa i dteanga a bhfóin féin anois, tá an cód Flutter comhroinnte imithe. Mar sin críochnaíonn an comhad breise iPhone do iOS níos sine ná 17 le v2.4.9.

## Tá athbhreithniú na bliana ar an bhfón freisin anois (2.7.7)

- **Comhad pearsanra do ríomhaire, le svaidhpeáil tríd:** clúdach, cárta ama, sealanna, dualgais, gradaim agus teastas oibre, leis na huimhreacha céanna atá san aip deisce. Tagann an stampa anuas anseo freisin, agus is féidir leat é a mhothú.
- **Le Steam Replay:** seasann uimhreacha Steam féin in aice le cinn do ríomhaire. Fiafraíonn an ríomhaire de Steam, mar sin fanann do logáil isteach ar an ríomhaire.
- **Cá bhfuil sé:** ar an leathanach “Leabharlann” i rith na bliana, agus timpeall na hAthbhliana díreach ar an gcéad leathanach den aip fóin. Is féidir leat breathnú siar ar bhlianta níos luaithe freisin.
- **Tá do roghanna ar an ríomhaire i bhfeidhm anseo:** glactar le hainmneacha folaithe, an teastas stuama agus an leathanach le Steam Replay. Teastaíonn an leagan seo nó ceann níos nuaí ón ríomhaire agus ón aip fóin.

## Clár eolais tar éis briseadh idirlín (2.5.1)

- **Clár eolais ar an bhfón:** an chéad uair eile a osclaíonn tú an aip fóin, luíonn clár os a cionn uair amháin: cé chomh fada a bhí an ríomhaire imithe, cad a lean ag rith agus cad a tháinig. Insíonn teachtaireacht duit cathain atá an ríomhaire ar ais agus conas a chríochnaigh an chomparáid.

### Cuir tic le bristeacha idirlín, féach orthu níos déanaí, agus féach gach seoladh IP (2.8.5)

- **Ciallaíonn tic imithe:** tá cnaipe “Marcáil mar léite” ag an nóta faoi bhriseadh. Ina dhiaidh sin imíonn sé ón bhforbhreathnú, ar an ríomhaire agus ar gach fón. Roimhe seo d’fhan sé lá iomlán.
- **Stair na mbristeacha:** scríobhann an ríomhaire síos cathain a bhí an t-idirlíon imithe, cá fhad, agus ar shroich gach rud Steam ina dhiaidh sin. Taispeánann ríomhaire agus fón é faoi “Idirlíon agus seoltaí IP”, leis an líon, an t-am iomlán agus an ceann is faide. Fútsa atá sé cá fhad a choinnítear é, an gcomhairtear bristeacha gearra agus an scríobhtar é ar chor ar bith (*Socruithe → Taisce*).
- **Cén gléas a bhfuil cén IP aige:** liostaíonn an leathanach céanna seoltaí an ríomhaire agus do chuid fón: líonra baile, líonra móibíleach, VPN, agus an seoladh a fheiceann an t-idirlíon lena thír. Cóipeálann tapáil ceann. Tagann an seoladh ar an idirlíon ó Cloudflare; is féidir leat é sin a mhúchadh.
- **Fanann Cloudflare mar Cloudflare:** uaireanta dúirt an aip fóin “Líonra baile” cé go raibh sí ceangailte trí Cloudflare. Ghlac sí le “gan a bheith ar eolas fós” mar “sa bhaile”. Anois taispeánann sí an bealach a ghlac an freagra deireanach i ndáiríre, agus dada fad nach raibh ceann ann.

### Sreang rabhaidh: cé mhéad atá ar iarraidh, cén fáth, agus conas é a dheisiú (2.8.6)

- **Gan “tá rud éigin cearr” a thuilleadh:** ainmníonn an tsreang rabhaidh gach cluiche atá buailte, leis na huaireanta san aip, na huaireanta ag Steam, an fritháireamh eatarthu agus an t-am ó stop Steam ag comhaireamh. Faoina bhun tá an chúis dhóchúil, mar shampla briseadh idirlín lena amanna, ar an ríomhaire agus ar an bhfón.
- **Deisigh le tapáil amháin:** críochnaíonn “Atosaigh an cluiche” an cluiche, tosaíonn sé arís é agus cúitíonn sé an t-am atá ar iarraidh. Le “Deisigh leis féin” déanann an aip é sin ina haonar, faoi dhó in aghaidh an chluiche ar a mhéad; ansin deir sí cad eile a chabhraíonn. Is féidir an dá cheann a mhúchadh, agus taispeánann an leathanach cad a deisíodh agus an bhfuil Steam ag comhaireamh arís.
- **Aláram níos luaithe:** ní thosaíonn nuashonrú den aip an fanacht ar fad as an nua a thuilleadh. Do chluiche atá críochnaithe cheana, is leor 30 nóiméad ar iarraidh le haghaidh aláraim in ionad trí uair an chloig. Tá an dá theorainn sna socruithe.

## Nuashonraíonn an aip Android í féin (2.5.2)

- **Nuashonruithe leo féin (Android):** lorgaíonn an aip leagan nua ar GitHub, íoslódálann sí é agus suiteálann sí é. Ceadaigh di uair amháin aipeanna a shuiteáil; ó Android 12 ar aghaidh ní fhiafraíonn sí ansin a thuilleadh. Taispeánann fóin níos sine ceist Android gach uair. Tá an cnaipe chun é a dhéanamh láithreach ag barr “Cad atá nua”.
- **Mar is maith leat:** suiteáil leis féin, íoslódáil agus fiafraigh, insint amháin nó múchta. Faoi “Casta”: cé chomh minic a fhéachann sí, ar Wi-Fi amháin, cathain is cead di suiteáil, agus í ag luchtú amháin.
- **Seiceáilte sula suiteálann sí:** cuireann an aip suim sheiceála an chomhaid i gcomparáid le suim GitHub agus a shíniú lena síniú féin. Scriostar comhad nach réitíonn.
- **iPhone:** ní ligeann Apple d’aip a suiteáladh ó ríomhaire í féin a athsholáthar. Deir an aip nuair atá leagan nua ann agus treoraíonn sí chuig an gcomhad.

## Aip Android: ar ais go leagan níos sine, agus ainm nua (2.7.5)

- **Ar ais go leagan níos sine:** oscail leagan níos sine i loga athruithe na haipe Android agus tapáil “Íosghrádaigh go …”. Deir rabhadh cad is féidir dul amú agus cad a chaillfidh tú. Fanann “Lean ar aghaidh” faoi ghlas ar feadh 10 soicind. Seiceálann an aip an comhad ó GitHub sula n-úsáideann sí é.
- **Ó v2.7.5 ar aghaidh, fanann gach rud:** cuirtear na leaganacha seo in ionad a chéile sa dá threo, le do ríomhairí péireáilte, do shocruithe agus do theachtaireachtaí. Scríobhann an aip do shocruithe síos ar dtús agus líonann sí isteach ar lig an seanleagan ar lár nuair a fhilleann tú.
- **Níos sine ná v2.7.5:** ní cheadaíonn Android é seo ach tar éis díshuiteála, agus scriosann sé sin na ríomhairí péireáilte, na socruithe agus na teachtaireachtaí ar an bhfón. Cuireann an aip an comhad seiceáilte isteach in “Downloads” agus taispeánann sí na trí chéim atá fágtha. Ní athraíonn aon rud ar an ríomhaire.
- **Nuashonruithe uathoibríocha ina dhiaidh sin:** de réir réamhshocraithe ní dhéanann an aip ach leaganacha nua a insint duit, mar sin ní dhreapann sí suas arís léi féin. Roghnaíonn tú é seo faoi *Socruithe na haipe → Nuashonruithe na haipe → Casta*.
- **Ainm nua:** *SIA: Remote Control* an t-ainm atá ar an aip fóin anois ar Android agus iPhone, *SIA Remote* go gearr faoin deilbhín. Seasann SIA do Steam Idle Automation. Fanann do ríomhairí péireáilte. Níl an bealach ar ais ann ar an iPhone, mar ní cheadaíonn Apple é.

## Android: giuirléid don scáileán baile (3.1.0)

- **Do ríomhaire ar an scáileán baile:** taispeánann an ghiuirléid dul chun cinn, am fágtha agus na cluichí atá ag rith lena gclúdaigh, a líonann le dath de réir mar a thagann siad níos gaire don sprioc. Cuireann sí í féin in oiriúint dá méid, ó stiall chaol go liosta iomlán. Osclaíonn tapáil an leathanach cuí nó an cluiche, fiafraíonn cnaipe amháin arís, tosaíonn nó stopann ceann eile. Ní féidir leis an ngiuirléid ach éachtaí a stopadh, mar fiafraíonn an aip sula ndíghlasálann sí aon cheann.
- **Gach giuirléid lena socruithe féin:** cén ríomhaire, am imeartha, éachtaí, Pacáistí saor in aisce nó gach rud in amharc amháin, geal nó dorcha, trédhearcacht, méid téacs, líon agus ord na gcluichí agus i bhfad níos mó. Cuir leis í i socruithe na haipe nó trí áit shaor ar an scáileán baile a choinneáil síos; ó Android 12 ar aghaidh, coinnigh an ghiuirléid síos chun í a athrú.
- **Éadrom ar an gceallra, agus as baile freisin:** fiafraíonn sí gach 30 nóiméad (inchoigeartaithe, nó nuair a thapáiltear í amháin), cuireann sí ar sos í féin nuair atá an ceallra íseal agus oibríonn sí trí do bhosca poist Cloudflare freisin. Fad atá an aip nó “Tuairiscigh láithreach” air, ní dhéanann sí ach éisteacht. Mura féidir teacht ar an ríomhaire, fanann na huimhreacha deireanacha lena n-am. Sa taispeántas ní thaispeánann sí ach an ríomhaire cumtha.
- **Android: is féidir “Taispeáin clúdaigh cluichí” a mhúchadh:** ansin ní lódálann an aip ná an ghiuirléid pictiúir ó Steam. Gheall an polasaí príobháideachais an lasc seo cheana, ach go dtí seo ní raibh sí ach ag an aip iPhone.

## iPhone: tagann an ghiuirléid suas le Android (3.1.3)

- **Leagan mór, am fágtha agus cnaipí:** tá an ghiuirléid ar fáil go mór anois freisin, agus go han-mhór ar an iPad, le liosta de na cluichí atá ag rith a líonann a gclúdaigh le dath. Taispeánann sí an t-am fágtha. Fiafraíonn cnaipe amháin arís, tosaíonn nó stopann ceann eile, an dá cheann gan an aip a oscailt. Ní féidir éachtaí a dhéanamh ansin ach a stopadh, mar fiafraíonn an aip sula ndíghlasálann sí aon cheann.
- **Gach giuirléid lena socruithe féin:** coinnigh síos í agus roghnaigh “Edit Widget”. Cén ríomhaire, cén réimse nó gach rud in amharc amháin, geal nó dorcha, dath, méid téacs, líon agus ord na gcluichí, cé chomh minic a fhiafraíonn sí agus i bhfad níos mó.
- **Fiafraíonn sí den ríomhaire léi féin:** gach 30 nóiméad mura roghnaíonn tú a mhalairt, trí do bhosca poist Cloudflare freisin. I Low Power Mode cuireann sí ar sos í féin. Mura féidir teacht ar an ríomhaire, fanann na huimhreacha deireanacha lena n-am.
- **Deir giuirléid fholamh cén fáth:** treoraíonn tapáil chuig leathanach nua san aip leis an gcúis, treoracha agus réamhamharc. Ainmníonn an comhad iPhone anois an tarraiceán a roinneann an aip agus na giuirléidí, ionas gur féidir le AltStore agus SideStore é a shocrú. Le Sideloadly agus Apple ID saor in aisce is dócha go bhfanfaidh an ghiuirléid folamh fós.

## Socruithe an fhóin in ord nua, mar an gcéanna i ngach áit ón tús (3.1.5)

- **Socruithe uile an ríomhaire in aon áit amháin:** ag bun leathanach an ríomhaire san aip fóin tá iontráil “Socruithe uile an ríomhaire” anois. Tá leathanach dearaidh an ríomhaire ann freisin, agus oibríonn go leor cnaipí as sin freisin, mar shampla seiceáil nua nó teachtaireacht tástála. Liostaítear de réir ainm ansin a n-oibríonn ar an ríomhaire amháin, mar eochracha a iontráil, logáil isteach agus scriosadh, in ionad iad a bheith ar iarraidh gan focal.
- **Na socruithe céanna i ngach áit, air ón tús:** díreach os a chionn roghnaíonn tú an roinntear rud agus cad a roinntear. Aontaíonn do ríomhaire agus a chuid fón leo féin anois. Deir an fón é uair amháin, agus cealaíonn tapáil amháin é agus tugann sí a shocruithe féin ar ais. Fágtar duine ar bith a dhiúltaigh roimhe seo i síocháin.
- **Lasc nua ar an ríomhaire:** “Cuir fóin san áireamh sa sioncronú” i socruithe an chianrialtáin fóin, air ón tús. Fágtar fóin nach bhfuil cead acu socruithe a athrú ar lár.
- **Nach roinntear riamh fós:** dearadh, dathanna agus gach rud rúnda. Athraítear a bhféadfadh fón é féin a ghlasáil amach leis ar an ríomhaire amháin fós.

## Aipeanna Android agus iPhone ar an mbonn céanna (3.1.4)

- **Android, gan an aip a oscailt:** is féidir an dul chun cinn beo a theorannú d’am imeartha, éachtaí nó pacáistí saor in aisce, stopann sé gach rud le cnaipe amháin agus taispeánann sé comhaireamh síos go dtí an chéad chluiche eile a chríochnaíonn. Má choinnítear deilbhín na haipe síos, tairgeann sé stádas, am imeartha, pacáistí saor in aisce agus stop.
- **Android, san aip:** tosaigh agus stop cluiche díreach ón liosta, roinn a leathanach siopa, scag a éachtaí agus féach cathain a dhíghlasáil tú iad. Socruithe nua: cé chomh minic a athnuaitear na huimhreacha, ceist roimh stopadh, creathadh, agus réamhamharc folaithe i malartóir na n-aipeanna (Android 13 agus níos déanaí).
- **iPhone:** lódálann liostaí ar aghaidh leo féin nuair a shroicheann tú an deireadh. Má chuireann iOS bac ar an gceamara nó ar na fógraí, deir an aip é anois agus treoraíonn sí chuig an socrú ceart in ionad pictiúr dubh nó dada a thaispeáint.
- **Ar aon chéim:** taistealaíonn na socruithe seo idir Android agus iPhone anois, lena n-áirítear cé na huaireanta a chomhaireann an rangú. Fanann dathanna agus dearadh ar leith ar gach gléas. Fanann a gceadaíonn córas amháin ansin, mar shampla é féin a nuashonrú ar Android.

## Cnaipe Sábháil in ionad gach rud a athrú láithreach (3.1.6)

- **Cnaipe Sábháil:** fanann socruithe a atógann an liosta reatha (nóiméid in aghaidh an chluiche, sprioc, ord, eisiaimh agus tuilleadh) anois go dtí go mbrúnn tú “Sábháil”. Stopann sábháil gach cluiche atá ag rith agus tosaíonn sí arís leis na socruithe nua. Comhairtear an t-am a raibh siad ag rith.
- **Android agus iPhone:** tá an cnaipe céanna ag na socruithe céanna ansin. Téann roinnt athruithe chuig an ríomhaire le chéile.

## Cuir éachtaí i gcomparáid (3.2.6)

- **Ar Android agus iPhone freisin:** “Cuir éachtaí i gcomparáid” ar leathanach staitisticí na haipe agus ar leathanach gach cluiche: an rangú, cara amháin agus gach éacht de chluiche leis an dáta. Cinneann tú ar an ríomhaire cé na fóin a bhfuil cead acu é a fheiceáil (`remote_friend_achievements`): mar atá do na huaireanta, gach ceann, iad siúd le “Rialú”, fóin riarthóra amháin nó ceann ar bith. Tá sé criptithe ar an mbealach, agus ní stórálann an fón aon chuid de.

## An aip fóin iomlán i bhfíor-am (3.7.1)

- **Bíonn a dtarlaíonn ar an ríomhaire ar an bhfón láithreach:** leanann gach leathanach a thaispeánann rud ó do ríomhaire leis féin, suas le huair sa soicind. Baineann sé sin leis an bhforbhreathnú, na liostaí, na staitisticí, na híoslódálacha agus gach ceann eile. Go dtí seo d’fhiafraigh gach leathanach arís gach cúpla soicind.
- **Ní thaistealaíonn ach a d’athraigh:** fanann an ríomhaire go dtí go bhfuil rud éigin difriúil agus ansin ní sheolann sé ach an chuid sin. Fad nach dtarlaíonn aon rud, ní sheoltar beagnach aon rud.
- **Saor in aisce ar an mbóthar freisin:** trí do bhosca poist Cloudflare coinníonn an aip líne amháin oscailte anois fad a fhéachann tú uirthi. Comhaireann Cloudflare fiche teachtaireacht uirthi mar iarratas amháin. Comhaireann an ríomhaire freisin: tar éis go leor uaireanta in aon lá amháin seolann sé níos annaimhe, gach 5 agus níos déanaí gach 30 soicind, ionas go mairfidh an teorainn saor in aisce.
- **Socraigh do bhosca poist uair amháin eile:** teastaíonn a leagan nua ón líne oscailte. Insíonn an ríomhaire duit, tógann sé cúpla cliceáil, agus ní gá aon fhón a phéireáil arís. Go dtí sin fiafraíonn an aip gach cúpla soicind ar an mbóthar, mar a rinne sí roimhe seo.
- **Android agus iPhone:** is féidir leis an dá aip é. I socruithe na haipe, tairgeann “Nuashonruithe fíor-ama” “I gcónaí”, “Ar an mbealach díreach amháin” agus “Múchta”. Níor triaileadh ar fhíor-iPhone é fós.

## Oíche chluichí le do chairde Steam (3.6.7)

- **Ar Android agus iPhone:** na grúpaí, na scagairí agus an crannchur céanna, sa taispeántas freisin. Cinneann tú ar an ríomhaire cé na fóin a bhfuil cead acu é a fheiceáil (`remote_night`): mar atá do na huaireanta, gach ceann, iad siúd le “Rialú”, fóin riarthóra amháin nó ceann ar bith. Taistealaíonn na hainmneacha criptithe, agus ní stórálann an fón aon chuid de.
- Téann ainmneacha do chairde agus na cluichí atá acu ón ríomhaire seo chuig an bhfón ansin, thar an líne chriptithe i gcónaí. Taispeánann Steam an dá rud do chách ar aon nós, agus ní stórálann an fón aon chuid de.

## Cuir d’am imeartha i gcomparáid le cairde ar an bhfón freisin (3.2.1)

- **Android agus iPhone:** osclaíonn an chomparáid le do chairde Steam anois ó leathanach staitisticí na haipe: d’áit, cé atá díreach os do chionn agus fút, gach duine in ord, agus gach cluiche in aice leis an gcara is mó a d’imir é. Gach uair an chloig nó an dá sheachtain dheireanacha, le cuardach.
- **Cara amháin:** tapáil ainm chun gach cluiche atá agaibh beirt a fheiceáil taobh le taobh, iad go léir nó iad siúd amháin ina bhfuil duine agaibh chun tosaigh. Fiafraíonn “Léigh arís” de Steam as an nua, tríd an ríomhaire.
- **Fanann ainmneacha i do lámha:** ní théann siad ach chuig fóin phéireáilte agus thar an líne chriptithe amháin, agus ní stórálann an fón aon chuid díobh. Socraítear ar an ríomhaire cé na fóin a bhfuil cead acu iad a fheiceáil: gach ceann, iad siúd le “Rialú”, fóin riarthóra amháin nó ceann ar bith (`remote_friends`).

## An dá am ar an bhfón: do na cluichí atá agat anois, agus leis na pacáistí saor in aisce go léir (3.7.2)

- **Leath ama, inste go macánta:** fad atá Pacáistí saor in aisce ag rith, taispeánann an leathanach Am imeartha ar an bhfón dhá am, gach ceann lena chéatadán, do Android agus iPhone araon: go dtí go mbeidh na cluichí atá agat anois déanta, agus go dtí go mbeidh gach rud déanta a thabharfaidh Pacáistí saor in aisce fós. Faoina bhun deir sé cé mhéad pacáiste atá fós le teacht agus cathain ba cheart é go léir a bheith críochnaithe. Taispeánann leathanach an bhrabhsálaí freisin é.
- **Meastachán amháin do chách:** ríomhann an aip deisce, na fóin agus leathanach an bhrabhsálaí leis na huimhreacha céanna anois. Go dtí seo ní raibh a fhios ag na fóin go gcuireann Pacáistí saor in aisce cluichí leis i gcónaí, ná go dtógann éachtaí sliotáin ó am imeartha.

## Oibríonn logáil isteach i Steam leis an bhfón arís, le rabhadh sula gcríochnaíonn sí (3.7.3)

- **Is mian le Steam é a fheiceáil lena shúile féin:** ní ghlacann an aip Steam a thuilleadh le nasc logála isteach a osclaíonn aip eile, éilíonn sí scanadh. Mar sin taispeánann an ríomhaire an cód QR go mór os comhair gach rud anois, agus treoraíonn an aip fóin go scanóir Steam, ar Android agus iPhone araon. Má tá an aip Steam ar an dara gléas, is féidir leis an bhfón an cód a thaispeáint é féin.
- **Rabhadh sula múchtar na soilse:** mura féidir leis an logáil isteach í féin a athnuachan a thuilleadh, mar shampla tar éis Windows nua, deir an ríomhaire agus an fón é fad a oibríonn sí fós, leis na huaireanta atá fágtha. Go dtí seo stop sí lá níos déanaí gan focal. Is féidir an dá rud a mhúchadh.

## Tógtar am imeartha as bloic, ar a leathanach féin (3.1.7)

- **Bloic in ionad liosta fada socruithe:** socraítear cad a ritheann, cá fhad agus cén t-ord anois ar an leathanach Am imeartha féin. Déantar plean de bhloic a ritheann i ndiaidh a chéile, mar shampla: cluichí íoctha suas go 36 go 384 uair ar dtús, ansin gach cluiche saor in aisce suas go 10 n-uaire. Is féidir leat roinnt pleananna a choinneáil agus athrú eatarthu.
- **Android agus iPhone:** osclaíonn na bloic chéanna ó leathanach Am imeartha na haipe.

## Faire cártaí (3.3.1)

- **Ar Android agus iPhone freisin:** deir leathanach na gcártaí trádála cathain a d’fhéach an ríomhaire go deireanach, cathain a fhéachfaidh sé arís agus cén fáth a bhfuil sé ag fanacht. Tá gach socrú ann freisin.

## Coinnigh súil ar do mhodanna Ceardlainne agus sábháil iad (3.5.9)

- **Ar Android agus iPhone:** an liosta céanna le cuardach agus scagairí, sa taispeántas freisin. Is féidir leat féachaint nua nó cóip a thosú as sin; fanann na comhaid ar an ríomhaire i gcónaí, agus ní sheoltar fillteáin riamh.
- Feiceann fóin na modanna lena staid agus lena méid, riamh fillteán den ríomhaire seo. Críochnaíonn cóipeanna ar an ríomhaire i gcónaí. Fanann cluichí folaithe folaithe.

## Cláir a thosaíonn agus a chríochnaíonn le do chluichí (3.5.8)

- **Ar Android agus iPhone:** feiceann tú cé na cláir atá oscailte agus cad a tharla go deireanach, sa taispeántas freisin, agus is féidir leat gach ceann a chasadh air nó a mhúchadh. Ní féidir le fón clár a chur leis ná a thosú, agus ní fheiceann sé comhad ná fillteán riamh.
- Feiceann an fón ainmneacha na gclár, an bhfuil siad oscailte agus cad a tharla go deireanach, ní comhad ná fillteán riamh. Is féidir le fóin a bhfuil cead rialaithe acu clár a chasadh air nó a mhúchadh. Ní féidir leo ceann a chur leis ná a thosú.

## Do chluichí ó shiopaí eile, curtha i gcomparáid le Steam (3.5.6)

- **Ar Android agus iPhone:** an liosta céanna le cuardach agus scagairí, sa taispeántas freisin. Ní sheoltar fillteáin riamh, fanann cluichí folaithe amuigh, agus cinneann tusa cé na fóin a bhfuil cead acu é a fheiceáil.
- Faigheann an fón na hainmneacha, na siopaí, cibé an bhfuil cluiche suiteáilte, d’uaireanta agus an meaitseáil le Steam. Ní fhaigheann sé fillteán riamh. Fanann cluichí folaithe amuigh.

## Do nótaí, do rátálacha agus do stádais féin do gach cluiche (3.5.5)

- **Ar Android agus iPhone:** léigh, scríobh, rátáil agus pionnáil ar an tolg, sa taispeántas freisin. Má athraíodh an nóta ar an ríomhaire idir an dá linn, ní fhorscríobhtar aon rud; insítear duit ina ionad sin. Ní choinníonn an fón cóip, agus cinneann tusa cé na fóin a bhfuil cead acu na nótaí a fheiceáil.
- Faigheann an fón gach ar scríobh tú, do rátálacha, na staideanna agus d’uaireanta, criptithe i gcónaí. Ní choinníonn sé aon chuid de. Is féidir le fóin a bhfuil cead rialaithe acu scríobh freisin. Fágtar cluichí folaithe ar lár.

## Féach na sábhálacha i do Steam Cloud agus cóipeáil go dtí do ríomhaire iad (3.5.3)

- **Ar Android agus iPhone:** an liosta céanna le cuardach agus scagaire, sa taispeántas freisin, agus cnaipe a chuireann an ríomhaire ag cóipeáil cluiche amháin nó gach ceann acu. Tuirlingíonn na cóipeanna ar an ríomhaire i gcónaí, agus ní fheiceann an fón aon ainmneacha comhad.
- Feiceann fóin na cluichí le líon agus méid a gcomhad, ní ainmneacha comhad ná ábhar riamh. Téann na cóipeanna chuig an ríomhaire i gcónaí. Fanann cluichí folaithe amuigh.

## Cé mhéad duine atá ag imirt do chluichí faoi láthair (3.5.2)

- **Ar Android agus iPhone:** an liosta céanna le cuardach agus scagaire, sa taispeántas freisin. Fanann cluichí folaithe amuigh.
- Faigheann an fón ainmneacha do chluichí, cé mhéad duine atá á n-imirt agus d’uaireanta féin. Fanann cluichí folaithe amuigh.

## Féach, athraigh agus faigh ar ais roghanna tosaithe do chluichí go léir (3.5.0)

- **Ar Android agus iPhone, le léamh amháin:** is féidir le rogha tosaithe clár ar bith a thosú, mar sin ní féidir le haon fhón ceann a athrú. Dubhaítear pasfhocail agus eochracha iontu sula seolann an ríomhaire iad.
- Le léamh amháin: is féidir le roghanna tosaithe clár ar bith a thosú, mar sin ní athraítear ach ar an ríomhaire iad. Dubhaítear pasfhocail agus eochracha iontu, fágtar cluichí folaithe ar lár.

## Féach cé na DLCanna atá ar iarraidh ó do chluichí agus cad a chosnaíonn siad (3.4.9)

- **Ar Android agus iPhone freisin:** taispeánann an leathanach “DLCanna do chluichí” sa leabharlann na liostaí céanna. Ní shábhálann an fón aon chuid de.
- Faigheann an fón ainmneacha agus praghsanna na DLCanna atá ar iarraidh, agus cé mhéad DLC de gach cluiche atá agat. Fanann cluichí folaithe amuigh.

## Féach cé acu de do chluichí nach féidir a cheannach a thuilleadh (3.4.7)

- **Ar Android agus iPhone freisin:** taispeánann an leathanach “Gan a bheith ar díol a thuilleadh” sa leabharlann an liosta céanna. Ní shábhálann an fón aon chuid de.
- Faigheann an fón ainmneacha na gcluichí seo, ó cathain atá siad imithe agus d’uaireanta iontu, agus ar iarratas cinn do liosta mianta freisin. Fágtar cluichí folaithe ar lár.

## Íoslódálacha Steam in amharc amháin (3.4.6)

- **Ar Android agus iPhone freisin:** taispeánann an leathanach “Íoslódálacha Steam” sa leabharlann an rud céanna. Is féidir le fón a bhfuil cead rialaithe aige slí a thabhairt don idláil nó ligean di leanúint ar aghaidh. Ní shábhálann an fón aon chuid de.
- Faigheann an fón ainmneacha agus méideanna a bhfuil á lódáil agus lódáilte ag Steam, an luas, agus an bhfuil an idláil ag tabhairt slí. Gan fillteáin. Is féidir le fón a bhfuil cead rialaithe aige ligean don idláil slí a thabhairt nó leanúint ar aghaidh.

## Oibrigh tú féin trí do charn na náire (3.4.4)

- **Ar Android agus iPhone freisin:** taispeánann an leathanach “Carn na náire” sa leabharlann na liostaí céanna. Is féidir le fón a bhfuil cead rialaithe aige stádas cluiche a shocrú freisin. Ní shábhálann an fón aon chuid de.
- Faigheann an fón ainmneacha do chluichí lena staid, d’uaireanta féin, an t-am críochnaithe agus cathain a d’imir tú i ndáiríre go deireanach. Is féidir leis staid cluiche a shocrú freisin.

## Caibinéad trófaithe leis na héachtaí is annaimhe agat (3.4.3)

- **Ar Android agus iPhone freisin:** taispeánann an leathanach “Caibinéad trófaithe” sa leabharlann na liostaí céanna agus an lasc. Ní shábhálann an fón aon chuid de.
- Faigheann an fón ainmneacha na n-éachtaí is annaimhe agat lena gcluichí, na pointí agus na suimeanna. Fanann cluichí folaithe amuigh.

## Dialann ar a d’imir tú i ndáiríre (3.4.1)

- **Ar Android agus iPhone freisin:** taispeánann an leathanach “Dialann imeartha” sa leabharlann na liostaí céanna. Ní choinníonn an fón aon chuid de agus ní féidir leis aon rud a scriosadh.
- Faigheann an fón cathain a d’imir tú cén cluiche agus cá fhad, agus fíoruaireanta do leabharlainne. Ní féidir aon rud a athrú ná a scriosadh ón bhfón.

## Cé na cluichí is féidir imeacht nuair atá tiomántán lán (3.4.0)

- **Ar Android agus iPhone freisin:** taispeánann an leathanach “Déan spás” sa leabharlann gach tiomántán agus an liosta céanna. Is féidir le fóin a bhfuil cead acu an ríomhaire a rialú cluiche a chosaint. Ní féidir aon rud a dhíshuiteáil ón bhfón.
- Faigheann an fón ainm gearr gach tiomántáin, a spás saor, agus ainm, méid, uaireanta féin, imirt dheireanach agus aois an chúltaca sábhála do gach cluiche. Gan fillteáin. Ní féidir aon rud a dhíshuiteáil ón bhfón.

## Seatanna scáileáin cóipeáilte isteach i d’fhillteán féin leo féin (3.3.8)

- **Ar Android agus iPhone freisin:** taispeánann an leathanach “Seatanna scáileáin” sa leabharlann cé mhéad pictiúr atá ag gach cluiche agus cé mhéad a bhfuil cóip díobh ann. Is féidir le fóin a bhfuil cead acu an ríomhaire a rialú cinn nua a chur á gcóipeáil. Tá réamhamhairc bheaga ar an bhfón múchta go dtí go gceadaíonn tú ar an ríomhaire iad, mar is féidir le seatanna scáileáin comhráite nó ainmneacha a thaispeáint.
- Ní théann chuig na fóin sin ach ainmneacha na gcluichí, uimhreacha, dátaí agus méideanna. Is féidir le fón a bhfuil cead rialaithe aige pictiúir nua a chur á gcóipeáil freisin.
- Múchta go dtí go gcasann tú air é, mar is féidir le seatanna scáileáin comhráite nó ainmneacha a thaispeáint. Ní sheoltar ach réamhamharc beag Steam, thart ar 200 picteilín ar leithead, thar an líne chriptithe, agus ach nuair a osclaíonn tú cluiche san aip. Ní stórálann an fón é.

## Tugann an tseiceáil Steam faoi deara nuair a athraíonn Steam rud éigin (3.3.7)

- **Ar Android agus iPhone freisin:** taispeánann an leathanach “Seiceáil Steam” sa leabharlann gach líne, agus an rud a dteastaíonn súil uaidh ar dtús. Is féidir le fóin a bhfuil cead acu an ríomhaire a rialú seiceáil a thosú. Ar an ríomhaire roghnaíonn tú cé na fóin a fheiceann í.
- Ní thaispeánann an leathanach ach cé na freagraí atá mar a bhíothas ag súil leo, riamh cad atá iontu.

## Do leibhéal Steam agus an bealach is saoire suas (3.3.5)

- **Ar Android agus iPhone freisin:** taispeánann an leathanach “Leibhéal Steam” sa leabharlann leibhéal, sprioc agus liosta. Is féidir le fóin a bhfuil cead acu an ríomhaire a rialú a iarraidh air fiafraí de Steam arís agus tacair níos saoire a lorg. Ar an ríomhaire roghnaíonn tú cé na fóin a fheiceann é.
- Téann do leibhéal, do XP agus suaitheantais an bhealaigh is saoire chuig na fóin sin. Is féidir le fón a bhfuil cead rialaithe aige iarraidh ar an ríomhaire fiafraí de Steam arís freisin.

## Sábhálacha cúltacaithe leo féin (3.3.4)

- **Ar Android agus iPhone freisin:** taispeánann an leathanach “Sábhálacha” sa leabharlann cé na cluichí a bhfuil cúltacaí acu, cathain a rinneadh iad agus cé chomh mór. Is féidir le fóin a bhfuil cead acu an ríomhaire a rialú cúltaca a thosú ansin. Ní théann aon chomhad chuig an bhfón riamh, agus ní chuirtear cúltacaí ar ais ach ar an ríomhaire.
- Ní théann chuig na fóin sin ach ainmneacha na gcluichí agus dáta agus méid na gcúltacaí, riamh comhad. Is féidir le fón a bhfuil cead rialaithe aige cúltaca a thosú freisin.

## Praghsanna mianta do do liosta mianta (3.3.3)

- **Ar Android agus iPhone freisin:** taispeánann an leathanach “Liosta mianta agus aláram margaí” sa leabharlann praghsanna, na praghsanna is ísle agus cathain a chríochnaíonn tairiscint, le cuardach agus scagairí. Is féidir le fóin a bhfuil cead acu an ríomhaire a rialú praghsanna mianta a shocrú ansin. Ar an ríomhaire roghnaíonn tú cé na fóin a fheiceann an liosta, agus ní choinníonn an fón aon rud.
- Téann an liosta, a phraghsanna agus do mhianta ansin ón ríomhaire seo chuig na fóin sin, thar an líne chriptithe amháin. Teastaíonn fón a bhfuil cead rialaithe aige chun mian a athrú.

## Ceannaigh cártaí atá ar iarraidh (3.2.7)

- **Ar Android agus iPhone freisin:** “Ceannaigh cártaí atá ar iarraidh” sna staitisticí agus ar leathanach na gcártaí trádála. Déanann an ríomhaire na suimeanna, osclaíonn an fón leathanach Steam ina bhrabhsálaí, áit a gcaithfidh tú a bheith logáilte isteach.
- Ag Steam, seiceáil na praghsanna agus brúigh an cnaipe ansin. Cuireann Steam orduithe ceannaigh isteach agus teastaíonn dóthain airgid i do Sparán Steam. Ní féidir cártaí a cheannaíonn tú a dhíol ná a thrádáil ar feadh seachtaine. Ní chomhairtear orduithe ceannaigh atá fós oscailte anseo.
- **Gach ceann acu, ní na chéad deich gcinn amháin:** léann an ríomhaire praghsanna gach tacair chomhoiriúnaigh anois beagán ar bheagán, bíodh an fón oscailte nó ná bíodh. Cuireann sé na ceisteanna mall go leor do Steam, mar sin tógann liosta fada roinnt uaireanta, agus tar éis atosaithe leanann sé ar aghaidh ón áit ar stop sé. (3.9.8)
- **Fanann seanphraghas le feiceáil, lena dháta:** roimhe seo d’imigh sé tar éis sé huaire agus tháinig sé ar ais mar “praghas anaithnid”. Ní líontar an tralaí le seanphraghsanna riamh go fóill; fiafraíonn an ríomhaire de Steam arís ar dtús. (3.9.8)
- **Feiceann tú cé chomh fada is atá sé:** taispeánann an ríomhaire agus an fón, mar shampla, “120 as 507” agus deir siad cén fáth a bhfuil praghas fós ar iarraidh. (3.9.8)
- **Críochnaigh a bhfuil tosaithe agat:** ní thaispeánann an liosta anois ach a bhfuil fós ar iarraidh ón gcéad suaitheantas eile de gach tacar, mar sin déantar dornán de 22 cárta in aghaidh an tacair. Tá an comhaireamh suas go dtí an leibhéal suaitheantais roghnaithe tapáil amháin uait. (4.0.1)
- **Sórtáil ar do bhealach féin:** an líon cártaí ar iarraidh is lú, is saoire, is mó imeartha nó de réir ainm, ar an bhfón freisin anois. (4.0.1)
- **Cad a thugann sé duit:** deir an leathanach cé mhéad suaitheantas, agus thart ar cé mhéad airgid, a theastaíonn don chéad leibhéal Steam eile, agus cé mhéad XP a thugann na tacair oscailte go léir le chéile. Comhairtear tacair iomlána agus cártaí atá fós le titim saor in aisce ar leithligh. (4.0.1)

## Dofheicthe do chairde (3.2.9)

- **Ar Android agus iPhone freisin:** taispeánann na leathanaigh d’am imeartha agus d’éachtaí an bhfuil tú folaithe, agus athraíonn “Taispeáin mé anois” nó “Folaigh mé arís” é don rith seo. Tá gach socrú ar an bhfón freisin.
- Fad atá cluichí á n-idláil, taispeánann Steam thú as líne do do chairde. Ina dhiaidh sin tagann do sheanstádas ar ais. Ní athraíonn sé aon rud faoi do phróifíl: fanann na huaireanta agus na cluichí a imríodh le déanaí infheicthe ansin, mar a cheadaíonn do shocruithe príobháideachais.

## Praghsanna íoctha (3.3.0)

- **Ar Android agus iPhone freisin:** taispeánann an leathanach “Praghsanna íoctha” sa leabharlann suimeanna, ceannacháin agus spriocdhátaí, le cuardach agus scagairí. Ní fheiceann ach fóin riarthóra é mura roghnaíonn tú a mhalairt ar an ríomhaire, agus ní choinníonn an fón aon rud.
- Téann an méid a cheannaigh tú agus an méid a chosain sé ansin ón ríomhaire seo chuig na fóin sin, thar an líne chriptithe amháin. Ní léitear ná ní sheoltar aon sonraí íocaíochta.

## Díol an fardal iomlán ar do luas féin (3.2.5)

- **Android agus iPhone:** fad atá an ríomhaire ag díol, taispeánann an leathanach baile an rud céanna le sos, stop agus luas. Ní thosaíonn an fón díol riamh agus ní dheimhníonn sé ceann riamh.
- **Ionas go gcoinníonn Steam Guard suas:** más mian leat, glac sos níos faide tar éis líon míreanna, fan fad atá an iomarca liostuithe gan deimhniú fós, agus roghnaigh an t-ord (mar atá sa liosta, an ceann is daoire nó is saoire ar dtús, cluiche ar chluiche). Fanann an deimhniú agatsa, san aip Steam.

## Folaigh cluichí aonair i ngach liosta (3.2.2)

- **Android agus iPhone:** tapáil cluiche, ansin “Folaigh an cluiche”. Taispeánann an leathanach *Liostaí* cé mhéad atá folaithe agus tugann sé ceann amháin nó iad go léir ar ais.
- **Leanann sé ag rith:** idlálann cluiche folaithe fós agus comhairtear sna hiomláin é fós. Sin an difríocht leis an liosta eisiachta, a stopann cluiche ach a leanann á thaispeáint.

## Aip Android: bain triail aisti gan ríomhaire (2.9.0)

- **Taispeántas:** osclaíonn *Bain triail as an taispeántas* ar an leathanach tosaigh folamh (nó ag bun shocruithe na haipe) ríomhaire cumtha le cluichí cumtha. Is féidir gach leathanach a oscailt agus a úsáid, ní sheoltar aon rud. Bhí sé seo ag an aip iPhone le tamall.
- **Cad a dhéanann an aip, in aon áit amháin:** ag bun shocruithe na haipe aimsíonn tú anois cad chuige an aip, cad a deir rialacha Steam faoi, an polasaí príobháideachais agus an cód foinseach.
- **Réidh do Google Play:** tá an comhad don siopa (`Google-Play.aab`) i ngach eisiúint anois freisin. Níl nuashonraitheoir dá cuid féin ag an aip istigh ann, mar is é Google Play a dhéanann é sin ansin. Leanann an aip ó GitHub á nuashonrú féin mar a bhí.
- **Sa taispeántas ní fheiceann tú ach an taispeántas:** fad atá sé oscailte, baineann na fógraí, an teachtaireacht bhuan, an tíl agus na giuirléidí leis an ríomhaire cumtha amháin. Leanann do fhíor-ríomhaire ag idláil, ach ní thuairiscíonn an fón faoi. Nuair a fhágann tú an taispeántas bíonn sé ar ais leis féin, agus ní chomhairtear an t-am sa taispeántas mar bhriseadh. Má fhágann tú an taispeántas oscailte agus má chuireann tú an fón i leataobh, tuairiscíonn do ríomhaire arís tar éis thart ar uair an chloig. (2.9.9)
- **Android: imíonn “Dul chun cinn beo” láithreach:** d’fhanadh an dul chun cinn sa bharra stádais suas le ceithre nóiméad tar éis duit é a mhúchadh, mar bhí an fón fós ag fanacht le freagra ón ríomhaire. Anois imíonn sé láithreach agus fanann sé imithe, tar éis na fógraí a mhúchadh agus a chasadh air arís freisin. Baineann an teachtaireacht bheag chiúin le “Tuairiscigh láithreach”; éilíonn Android í fad atá an líne oscailte. (2.9.9)

## Bainistigh fóin: gach fón lena eochair agus lena chearta féin (2.5.7)

- **Gach fón as féin:** liostaíonn *Socruithe → Cianrialtán fóin* gach fón péireáilte le hainm, gléas, cathain a chonacthas go deireanach é agus cén bealach. Is féidir gach ceann a athainmniú agus a logáil amach ina aonar, fanann na cinn eile péireáilte.
- **Cearta:** Féachaint amháin, Rialú nó Riarthóir do gach fón. Níl cead ach ag fón riarthóra na cinn eile a bhainistiú. Seiceálann an ríomhaire na cearta ag gach iarratas; ní dhéanann an aip ach a bhfuil toirmiscthe a fholú.
- **Ciallaíonn logáilte amach amuigh, ar an mbóthar freisin:** tá a eochair féin ag gach fón anois chuig an ríomhaire agus chuig an mbosca poist Cloudflare. Go dtí seo níor dhún cód nua an bosca poist ar sheanfhóin. Iarrann an ríomhaire ort bosca poist níos sine a shocrú uair amháin eile; ní thugann na fóin aon rud faoi deara.
- **Gan péireáil arís:** leanann fóin atá péireáilte cheana mar a bhí agus faigheann siad a n-eochair leo féin leis an aip nua. Deir fón a logáladh amach é go cineálta agus tairgeann sé péireáil arís.
- **Gan an fhuinneog freisin:** déanann `steam-idle phones` an rud céanna ar líne na n-orduithe, agus déanann fón riarthóra san aip fóin é.

## Socruithe an chláir ar an bhfón (2.9.8)

- **Tá beagnach gach lasc, uimhir agus rogha den chlár ríomhaire ar an bhfón anois:** faoi *Socruithe → Socruithe an chláir*, leis na leathanaigh chéanna atá san fhuinneog. Bíonn a n-athraíonn tú i bhfeidhm ar an ríomhaire láithreach, sa bhaile agus ar an mbóthar.
- **Aimsigh in ionad scrollála:** téann cuardach amháin trí gach leathanach. Taispeánann gach socrú cad a dhéanann sé agus cad atá molta, agus tugann tapáil amháin an moladh ar ais.
- **Cinneann tusa cé aige a bhfuil cead:** ní dhéanann fóin le “Féachaint amháin” ach féachaint. Is féidir *Tá cead ag fóin le “Rialú” socruithe an chláir a athrú* a mhúchadh. Teastaíonn fón riarthóra i gcónaí ó leathanaigh faoi rochtain, logálacha isteach agus seirbhísí eile.
- **Ar an ríomhaire amháin fós:** táblaí, logálacha isteach, cnaipí, an dearadh agus cúpla rud a d’fhéadfadh tú a ghlasáil amach. Ní thaistealaíonn pasfhocail agus eochracha riamh, ní fheiceann an fón ach an bhfuil ceann stóráilte. Leanfaidh tuilleadh céim ar chéim.

## Ainm an ghléis seo (2.7.3)

- **Gan “iPhone” gan ainm a thuilleadh:** taispeánann an ríomhaire an múnla beacht leis féin anois, mar shampla “iPhone 17 Pro”. Tuairiscíonn fóin atá péireáilte cheana é an chéad uair eile a shroicheann siad an ríomhaire, ní gá do dhuine ar bith péireáil arís.
- **An t-ainm ó shocruithe an iPhone:** folaíonn Apple ó aipeanna é. Tá cead ag an aip Shortcuts é a léamh agus a thabhairt ar láimh: taispeánann *Socruithe → Ainm an ghléis seo* san aip fóin na ceithre chéim. Le huathoibriú fanann sé cothrom le dáta leis féin.
- **Nó ainm de do chuid féin:** san áit chéanna is féidir leat ceann a chlóscríobh, nó an múnla a thaispeáint i gcónaí. Tagann ainm a tugadh ar an ríomhaire ar dtús.

### Taispeánann fóin Android a múnla (2.8.7)

- **“Galaxy S24 Ultra” in ionad “SM-S928B”:** i liosta na bhfón, feictear fón Android anois leis féin faoin ainm múnla a ndíoltar é faoi. Tugann an aip níos mó ná 12,000 fón agus taibléad ó liosta poiblí gléasanna Google léi, ní chuardaítear aon rud ar líne.
- **Cinneann tusa:** tairgeann *Socruithe na haipe → Ainm an ghléis seo* an múnla (molta), an t-ainm ó shocruithe Android nó ceann de do chuid féin. Tagann ainm a tugadh ar an ríomhaire ar dtús.
- **An déantóir chun tosaigh, más mian leat:** déanann lasc nua “Google Pixel 8” de “Pixel 8” agus “Apple iPhone 17 Pro” de “iPhone 17 Pro”. Tá sí ann ar Android agus ar an iPhone, agus múchta ar dtús.
- **Gan péireáil arís:** tuairiscíonn fóin atá péireáilte cheana é an chéad uair eile a shroicheann siad an ríomhaire. As seo amach tuairiscíonn siad ainm nua nó leagan nua Android freisin.
- **iPhone: lasc an déantóra os comhair na súl:** tá “Taispeáin an déantóir roimh an múnla” díreach i *Socruithe na haipe* anois, ní hamháin taobh thiar de “Ainm an ghléis seo”. Nuair a úsáideann d’fhón a ainm féin, deir an lasc nach n-athraíonn sí aon rud faoi láthair. Deir Android é freisin. (2.9.3)

## Teachtaire idir ríomhaire agus fóin, criptithe ó cheann ceann (2.5.8)

- **Scríobhaigí chuig a chéile:** seolann an leathanach nua *Teachtaire* teachtaireachtaí ón ríomhaire chuig fón agus ar ais. Le roinnt fón tá comhráite aonair agus grúpaí ann, ó fhón go fón freisin. Sa bhaile thar Wi-Fi, ar an mbóthar thar do bhosca poist Cloudflare féin.
- **Criptithe ó cheann ceann:** séalaíonn an gléas seolta gach teachtaireacht, agus ní féidir ach leis na cinn a fhaigheann í í a oscailt. Ní féidir le Cloudflare ná, idir dhá fhón, leis an ríomhaire sa lár í a léamh. Caitear seaneochracha amach go rialta, agus ní fhaigheann fón a logáladh amach aon teachtaireachtaí nua.
- **Fíor-rúnda:** clúdaigh teachtaireachtaí go dtí go dtapálann duine iad, lig dóibh iad féin a scriosadh tar éis a léite, cuir uimhir shábháilteachta 60 digit i gcomparáid, nó scrios gach rud le cnaipe amháin.
- **Cinneann tusa:** cad a scaoileann fógra, an bhfeiceann daoine eile gur léigh tú rud, cé chomh fada a fhanann teachtaireachtaí agus cé chomh minic a athraíonn na heochracha. San aip deir “Cad atá cosanta” cad atá sábháilte agus cad nach bhfuil.

**Cad atá cosanta**

- Séalaítear gach teachtaireacht ar an ngléas a sheolann í agus ní osclaíonn sí ach ar na cinn a fhaigheann í (HPKE le X25519 agus AES-256, sínithe le Ed25519). Ní féidir le Cloudflare í a léamh ná, idir dhá fhón, leis an ríomhaire sa lár.
- Feiceann an ríomhaire cé a scríobhann chuig cé agus cathain, agus cé mhéad go garbh. Ní fheiceann Cloudflare ach go bhfuil rud éigin ag dul thar bráid.
- Athraítear eochracha litreach go rialta agus caitear amach iad. Cibé rud a thaifeadann duine éigin inniu, ní féidir é a oscailt a thuilleadh cúpla seachtain ina dhiaidh sin, fiú le gléas goidte.
- Gan cosaint: gléas díghlasáilte nó ionfhabhtaithe, seatanna scáileáin, duine ag féachaint thar do ghualainn. Go dtí go gcuireann tú an uimhir shábháilteachta i gcomparáid, glactar leis an gcéad eochair ar iontaoibh. D’fhéadfadh ríomhairí candamacha amach anseo litreacha taifeadta a oscailt.
- Leis na socruithe céanna ar gach gléas, insíonn na cinn atá páirteach a socruithe dá chéile, séalaithe mar gach teachtaireacht. Ní ghlacann aon ghléas páirt gan ‘tá’ ar an ngléas féin. Is féidir le cibé gléas atá páirteach socruithe a athrú do na cinn eile freisin, mar shampla cathain a scriostar seanteachtaireachtaí.
- Níor sheiceáil aon saineolaí seachtrach an teachtaire seo. Le haghaidh fíorchóid lainseála, lean ort ag úsáid an teileafóin dheirg le do thoil.

**Teachtaire: na socruithe céanna ar gach gléas (2.9.5)**

- **Lasc amháin, agus aontaíonn gach gléas:** cas air “Na socruithe céanna ar gach gléas” i socruithe an teachtaire. Athraigh rud ar ghléas amháin, mar shampla cé chomh fada a fhanann teachtaireachtaí, agus athraíonn sé ar an ríomhaire agus ar gach fón atá páirteach, i gcomhráite aonair agus i ngrúpaí araon.
- **Fiafraithe uair amháin, ansin riamh arís:** taispeánann gach gléas eile an cheist uair amháin, agus ní athraíonn aon rud ansin sula ndeir tú tá. Ina dhiaidh sin ritheann sé leis féin, ar an mbóthar freisin. Tagann gléas a bhí múchta suas an chéad uair eile a bhíonn sé ar líne.
- **Grúpaí freisin:** is féidir leat grúpa a athainmniú agus cé atá ann a athrú ó gach gléas atá páirteach, ní hamháin ón gceann a rinne é.
- **Cinneann tusa cad a roinntear:** faoi “Cad a roinneann an gléas seo leis na cinn eile” is féidir le gach gléas socruithe aonair a choinneáil aige féin, nó imeacht arís am ar bith. Taistealaíonn na socruithe séalaithe mar gach teachtaireacht. Teastaíonn an leagan seo ó gach gléas.

**Na socruithe céanna ar gach gléas, ní hamháin sa teachtaire (2.9.7)**

- **Athrú amháin, agus tá sé i bhfeidhm i ngach áit:** tá a leathanach féin ag “Na socruithe céanna ar gach gléas” anois i socruithe an ríomhaire agus na bhfón. Seachas an teachtaire clúdaíonn sé cad faoina gcuirtear in iúl duit, an loga, an ping, an loga athruithe, nuashonruithe, an bealach chuig an ríomhaire agus tuilleadh. Glacann an ríomhaire páirt leis na socruithe atá aige i gcoiteann leis na fóin.
- **Cad a fhanann ag gach gléas:** ní roinntear dearadh, dathanna, méideanna téacs, logálacha isteach, eochracha ná fillteáin riamh. Faoi “Roinnte ó na socruithe eile” is féidir le gach gléas ábhair iomlána a fhágáil ar lár freisin.
- **Air cheana féin?** Ansin fiafraíonn gach gléas uair amháin eile an bhfuil cead ag na socruithe eile páirt a ghlacadh. Go dtí go ndeir tú tá, ní roinntear ach an teachtaire. Teastaíonn an leagan seo ó gach gléas.

## Aip iPhone le Liquid Glass (1.4.2)

- Ó 1.4.2 tá an aip iPhone dúchasach (SwiftUI). Ar **iOS 26** tarraingítear í in *Liquid Glass* Apple; ar iOS 17–18 i ngloine shioctha. Suiteáil `…-iOS-unsigned.ipa` le Sideloadly mar a rinne tú roimhe – fanann do ríomhairí péireáilte.
- Roghnaíonn **Socruithe → Dearadh** an chuma (uathoibríoch, Liquid Glass, gloine shioctha, cártaí daingne), gloine shoiléir nó ghnáthghloine, dath aiceanta, cúlra (saighneáin, grádán, clúdach cluiche, simplí), dorcha/geal agus creathadh. Osclaíonn **Casta** ga na gcúinní, spásáil, claochlú, barra na gcluaisíní agus barra stádais (iOS 26), clúdaigh, fáinne nó barra, eatramh athnuachana, méid an loga, *fiafraigh roimh stopadh*. Tá luachanna molta marcáilte.
- Leanann deilbhín na haipe an scáileán baile: geal, dorcha, daite, agus ar iOS 26 gloine shoiléir nó dhaite. Is féidir le iPhones níos sine ná iOS 17 an leagan clasaiceach Flutter a úsáid (`…-iOS-Flutter-classic.ipa` sa ZIP All-Files de v2.4.9, an ceann deireanach).

## Aip iPhone le gach sonra agus dearadh nua (2.0.5)

- **Osclaíonn gach cárta:** tá a leathanach féin anois ag am imeartha, éachtaí, Pacáistí saor in aisce, leabharlann, uaireanta iomlána, sreang rabhaidh agus imeachtaí Steam. Tá ag gach cluiche freisin, le praghas, am críochnaithe, ProtonDB agus a éachtaí. Fanann cinn rúnda clúdaithe go dtí go dtapálann tú iad. Tá na leathanaigh chéanna ag an aip Android.
- **Cuma nua do iOS 27:** líonann clúdaigh le dath ón mbun go dtí go sroichtear an sprioc, deir figiúirí móra in amharc amháin cad atá ar siúl, agus is Liquid Glass iad cártaí agus cnaipí. Faigheann iPhoneanna níos sine ó iOS 17 gloine shioctha.
- **Lasmuigh den aip freisin:** Live Activity ar an scáileán glasála agus sa Dynamic Island, giuirléidí, lasca in Control Center, Siri agus Shortcuts, agus creathadh. Is féidir gach rud a mhúchadh nó a choigeartú sna socruithe.
- **Nóta macánta:** agus í suiteáilte le Sideloadly, is dócha nach dtaispeánfaidh na giuirléidí ach leid in ionad uimhreacha, mar tá cead Apple d’fhillteán comhroinnte ar iarraidh ón gcomhad gan síniú. Go dtí seo níor rith na breiseanna ach in insamhlóir Apple, ní ar fhíor-iPhone.

## Aip iPhone: ainm, taispeántas agus AltStore (2.0.6)

- **Ainm nua ar an iPhone:** *Idle Remote* an t-ainm atá ar an aip anois. Ní táirge oifigiúil de chuid Valve í. Coinníonn an clár ríomhaire agus an aip Android a n-ainmneacha, agus fanann do ríomhairí péireáilte.
- **Bain triail aisti gan ríomhaire:** osclaíonn *Bain triail as an taispeántas* ar an scáileán tosaigh nó faoi *Maidir leis* gach leathanach le ríomhaire cumtha agus cluichí cumtha. Deir meirge é, ní théann aon rud chuig Steam, agus comhairtear soicind amháin mar nóiméad amháin.
- **Tá TestFlight agus AltStore PAL ullmhaithe, ach gan a bheith oscailte fós.** Teastaíonn cuntas íoctha Apple uathu agus seiceáil Apple ar gach leagan. Go dtí sin suiteáil le Sideloadly mar a bhí. Níl AltStore PAL ar fáil ach san AE, sa tSeapáin agus sa Bhrasaíl.

## Fógraí – díreach ón aip fóin (2.3.7)

- **Android: láithreach, gan an dara haip:** coinníonn an aip fóin a líne féin chuig an ríomhaire, sa bhaile go díreach agus ar an mbóthar trí do bhosca poist féin. Taispeánann Android teachtaireacht bheag chiúin chuige, ar féidir leat í a fholú. Roghnaíonn tú cad a thuairiscítear.
- **iPhone: ullmhaithe, gan a bheith críochnaithe:** teastaíonn cuntas forbróra íoctha Apple agus eochair i do bhosca poist Cloudflare féin ó fhíorbhrú. Go dtí sin cinneann iOS cathain is cead don aip féachaint, mar sin is féidir le teachtaireacht a bheith déanach.
- **Cnaipe tástála:** ar an ríomhaire agus san aip fóin. Fanann an aip ntfy mar bhealach eile, ach níl gá léi a thuilleadh.
- **Má úsáideann tú an bosca poist:** socraigh uair amháin eile ar an ríomhaire é, ansin tagann teachtaireachtaí láithreach ar an mbóthar freisin. Fanann na fóin péireáilte.

**Insíonn an aip fóin duit faoi leaganacha nua (4.0.2)**

- **Labhraíonn do ghuthán nuair a bhíonn leagan nua amuigh:** ainmníonn an teachtaireacht an leagan agus deir sí in aon líne amháin cad atá nua, i dteanga na haipe. Osclaíonn tapáil an loga athruithe.
- **Gan tuile nua:** tuairiscítear an chéad leagan láithreach, agus tagann gach a leanann laistigh de shé huaire an chloig le chéile in aon teachtaireacht amháin. Is féidir uair sa lá nó gach ceann aonair freisin, nó gan aon cheann ar chor ar bith.
- **Android agus iPhone:** tá an dá aip in ann é a dhéanamh. Gan brú Apple, is é iOS a shocraíonn cathain is féidir le iPhone féachaint, mar sin d’fhéadfadh an teachtaireacht a bheith uaireanta an chloig déanach ansin. Deir an aip é sin in aice leis an lasc.
- **Aimsíonn do ríomhaire an leagan:** cuireann clár an ríomhaire ar aghaidh é chomh luath is atá na comhaid réidh, fiú má tá sé féin díreach tar éis nuashonrú. Caithfidh a chuardach féin ar nuashonruithe a bheith ar siúl chuige sin.

**Fógraí: teachtaireacht amháin in ionad 29, agus socruithe níos slachtmhaire (2.9.6)**

- **Teachtaireacht amháin in ionad 29:** bailítear pacáistí nua saor in aisce agus cluichí críochnaithe agus tagann siad le chéile, mar “Tá 29 pacáiste nua saor in aisce anseo 💸”, leis na chéad ainmneacha thíos. Comhairtear pacáistí a chuireann an clár leis féin a luaithe a fheictear iad anois freisin.
- **Cad ar dtús, ansin cathain:** fiafraíonn leathanach fógraí na haipe fóin san ord seo anois cad ba mhaith leat cloisteáil faoi agus cathain: a luaithe atá rudaí ciúin, ag eatramh seasta, uair sa lá nó láithreach. Tá an “Cathain” i bhfeidhm do gach fón den ríomhaire seo agus is féidir é a athrú ar an bhfón agus ar an ríomhaire.
- **Do lucht leanúna turscair:** tá gach pacáiste mar theachtaireacht dá chuid féin ann fós, mar “Láithreach, gach ceann aonair (go leor teachtaireachtaí)”. Níl ann ach nach é an réamhshocrú a thuilleadh é.
- **Bhog ntfy go dtí an cúl:** tá an aip bhreise fillte isteach agus mínithe níos fearr. Ar Android ní theastaíonn sí ó dhuine ar bith, tuairiscíonn an aip fóin léi féin. Ní chabhraíonn sí ach ar an iPhone más gá do theachtaireachtaí teacht láithreach.

## Brú chuig an bhfón (1.8.8)

Sroicheann sé an fón fiú nuair atá an aip fóin dúnta nó nuair atá tú as baile. Taispeánann an aip ntfy, atá saor in aisce, na teachtaireachtaí. Téann siad trína freastalaí, ar féidir leis iad a léamh agus a fheiceann seoladh idirlín an ríomhaire seo.

1. Suiteáil an aip saor in aisce ntfy ar an bhfón (App Store nó Google Play).
2. Tapáil + ansin agus cuir isteach ainm an chainéil thíos.
3. Seol tástáil.

- **Conas a oibríonn sé:** ní cheadaíonn Apple brú d’aipeanna a suiteáladh le Sideloadly, mar sin faigheann an aip saor in aisce *ntfy* (iPhone agus Android) na teachtaireachtaí. Cas air é, iontráil an cainéal príobháideach in ntfy uair amháin, seol tástáil.
- **Aláram nuair a thiteann an ríomhaire ina thost:** má reonn an ríomhaire nó má chailleann sé cumhacht nó idirlíon, buaileann an fón tar éis 30 nóiméad (inchoigeartaithe). Luíonn an t-aláram réidh ar an bhfreastalaí, agus leanann an ríomhaire á bhrú siar fad a mhaireann sé.
- **Ón bhfón freisin:** tá rannán nua ag na haipeanna fóin a chasann brú air, a thaispeánann agus a chóipeálann an cainéal agus a sheolann tástáil.
- **Cinneann tusa:** múchta de réir réamhshocraithe, mar téann na teachtaireachtaí tríd an bhfreastalaí ntfy. Is féidir a shocrú cad a thuairiscítear, uaireanta ciúine, bailiú, tábhacht, teorainn laethúil, freastalaí féin agus tuilleadh, sa mhód freastalaí gan fuinneog freisin.
- Ceadaíonn ntfy.sh líon teoranta teachtaireachtaí in aghaidh an tseolta idirlín agus an lae. Taobh thiar de VPN roinneann tú iad le strainséirí. Le cuntas ntfy saor in aisce agus a chomhartha tá do liúntas féin agat.

## Tuairisc na maidine (1.9.6)

Teachtaireacht ghearr gach maidin: cé mhéad uair a tháinig isteach ón tuairisc dheireanach, cluichí nua saor in aisce, éachtaí agus earráidí. Níl ach uimhreacha sa mhéid a théann chuig d’fhón trí fhreastalaí brú eachtrach, mura gceadaíonn tú ainmneacha cluichí ansin.

- **Gach maidin ar d’fhón:** cé mhéad uair a tháinig isteach ón tuairisc dheireanach agus do na cluichí, cluichí nua saor in aisce, éachtaí, earráidí agus cad atá ag rith faoi láthair. Tagann an tuairisc san aip fóin, agus trí ntfy freisin má tá brúfhógraí casta air.
- **Ní chomhairtear aon rud faoi dhó:** cuimhníonn an clár ar phictiúr de do leabharlann agus cuireann sé i gcomparáid é an mhaidin dár gcionn. Ní athraíonn stopanna, sosanna ná nuashonruithe eatarthu aon rud.
- **Is beag a fhágann do theach:** níl ach uimhreacha sa mhéid a théann tríd an bhfreastalaí ntfy. Ní théann ainmneacha cluichí ansin ach má chasann tú féin air é sin.
- **Cinneann tusa:** am agus laethanta, cad atá inti, cé mhéad ainm, cé chomh déanach is féidir léi teacht fós nuair a bhí an ríomhaire múchta, gan teachtaireacht nuair nár tharla aon rud. Taispeánann cnaipe an tuairisc am ar bith.

## Logáil isteach Steam leis an bhfón (2.0.3)

Nuair a theastaíonn logáil isteach nua ó Phacáistí saor in aisce, tosaíonn tapáil amháin san aip fóin í. Taispeánann an ríomhaire cód QR, scanann tú é leis an aip oifigiúil Steam agus ceadaíonn tú ansin é. Ní théann aon phasfhocal tríd an gclár seo. Teastaíonn an cianrialtán fóin criptithe.

- **Tosaigh ar an bhfón, scan ag an ríomhaire:** nuair atá logáil isteach Steam as feidhm, taispeánann an aip fóin cén ríomhaire atá ag fiafraí. Tapáil amháin agus taispeánann an ríomhaire sin cód QR, scanann tú agus ceadaíonn tú é san aip oifigiúil Steam, agus leanann Pacáistí saor in aisce ar aghaidh ón áit ar stop sé.
- **Fanann do phasfhocal ag Steam:** ní théann sé tríd an gclár seo riamh. Ní thaistealaíonn an nasc ach thar an gceangal criptithe chuig d’fhón, riamh trí ntfy agus riamh isteach sa loga. Ná ceadaigh ach nuair a thapáil tú féin díreach roimhe.
- **Athnuann sé é féin:** coinníonn an ríomhaire an logáil isteach cheadaithe criptithe le AES-256 agus athnuann sé gan bhrabhsálaí í. Is féidir leat é sin a mhúchadh, agus an teachtaireacht chuig an bhfón, an t-am feithimh agus an t-ainm a thaispeánann Steam a shocrú freisin.
- **Nóta macánta:** tástáladh i ndáiríre an nasc a iarraidh ar Steam. Go dtí seo níor tástáladh gach rud tar éis an cheadaithe ach le Steam insamhalta.

## Steam Deck (1.9.2)

Taispeánann breiseán do [Decky Loader](https://decky.xyz/) stádas na hidlála sa Game Mode. Ní dhéanann an Deck ach féachaint agus orduithe a thabhairt; ar an ríomhaire a tharlaíonn an idláil féin i gcónaí.

1. **Faigh Decky:** suiteáil Decky Loader sa Desktop Mode, mura bhfuil sé agat fós.
2. **Lódáil an breiseán:** fós sa Desktop Mode, íoslódáil `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` ón eisiúint. Ná díphacáil é.
3. **Suiteáil:** ar ais sa Game Mode brúigh an cnaipe **…** → Decky (deilbhín plocóide) → giar. Cas air *Developer mode* faoi *General*, ansin roghnaigh *Developer → Install Plugin from ZIP File → Browse*.
4. **Péireáil:** cas air an cianrialtán fóin ar an ríomhaire. Sa bhreiseán roghnaigh *Cuardaigh an líonra baile* nó clóscríobh an seoladh, cuir an méarlorg i gcomparáid leis an gceann ar an ríomhaire agus clóscríobh an cód 8 gcarachtar.

- **Taispeánann sé:** am imeartha, éachtaí agus Pacáistí saor in aisce le dul chun cinn agus am fágtha, na cluichí atá ag rith anois, agus cén fáth a bhfuil rud éigin ar sos. Taispeánann ponc ar an deilbhín é in aon amharc amháin: glas = ag rith, buí = ag fanacht, liath = múchta, dearg = gan teacht ar an ríomhaire.
- **Teachtaireachtaí:** sprioc bainte amach, gach rud críochnaithe, pacáistí curtha leis, stoptha; tuilleadh faoi *Socruithe*, roghanna breise faoi *Casta*.
- **Slándáil:** an criptiú, an tseiceáil teastais agus na cóid aonuaire céanna leis an aip fóin. Stóráiltear an phéireáil ar an Deck i gcomhad nach féidir ach le húsáideoir an Deck a léamh; níl an comhad féin criptithe. Coinníonn *Cód nua* nó pasfhocal nua ar an ríomhaire Deck caillte amuigh.
- **Nuashonruithe:** ní nuashonraíonn Decky breiseáin ó chomhad ZIP leis féin. Suiteáil an ZIP nua ar an mbealach céanna; fanann do phéireáil.
- **Nóta macánta:** go dtí seo tástáilte gan fíor-Steam Deck. Is iad fócas an rialaitheora, an méarchlár ar an scáileán agus an fuireachas na háiteanna is dóichí le haghaidh iontas.

## Ar an mbóthar

### Cianrialtán fóin ar an mbóthar (gan VPN) (2.1.6)

Bain an ríomhaire seo amach ó áit ar bith. Casann an fón agus an ríomhaire le chéile ag bosca poist i do chuntas Cloudflare féin atá saor in aisce. Ní iompraíonn Cloudflare ach litreacha séalaithe: tá siad criptithe, agus níl an eochair ach ag an ríomhaire seo agus ag d’fhóin phéireáilte.

1. Cruthaigh cuntas saor in aisce ag Cloudflare (nó úsáid an ceann atá agat).
2. Oscail leathanach na gcomharthaí. Tá gach rud líonta isteach cheana: “Continue to summary”, ansin “Create Token”, agus cóipeáil é.
3. Greamaigh anseo é agus socraigh. Úsáideann an clár an comhartha uair amháin agus ní choinníonn sé é.
4. Ansin péireáil d’fhón leis an gcód QR. Is leor uair amháin, don bhaile agus don bhóthar.

- **Sroich do ríomhaire ó áit ar bith:** buaileann fón agus ríomhaire le chéile ag bosca poist beag i do chuntas Cloudflare féin saor in aisce. Socraigh uair amháin é le cúpla cliceáil sna Socruithe, grúpa Cianrialtán fóin. Foghlaimíonn na haipeanna fóin an bealach leo féin an chéad uair eile a osclaíonn tú sa bhaile iad, gan cód QR nua. Sa bhaile leanann siad ag labhairt leis an ríomhaire go díreach.
- **Ní léann duine ar bith leat:** séalaítear gach teachtaireacht le AES-256 sula bhfágann sí an ríomhaire nó an fón. Ní iompraíonn Cloudflare ach clúdaigh dhúnta. Ní osclaítear aon phort i do ródaire, agus cinneann tú an bhfuil cead ag an bhfón rialú, logáil isteach in Steam agus an loga a fheiceáil ar an mbóthar, nó féachaint amháin.
- **Tástáilte ar fhíor-iPhone:** oibríonn an bealach trí Cloudflare ar shonraí móibíleacha, fiú le ríomhaire agus fón gach ceann ina VPN féin (Proton VPN). Is féidir le VPN fanacht air, ar an dá ghléas.
- **Cárta amháin in ionad dhá cheann:** tá Wi-Fi sa bhaile agus Cloudflare ar an mbóthar le chéile anois, le mínithe níos simplí. Nuair atá an bosca poist socraithe, imíonn a chéimeanna socraithe.
- **Fanann an seoladh:** coinnítear an seoladh sa chód QR i gcuimhne. Ní úsáidtear ceann eile ach tar éis duit é a dheimhniú. Níl fóin atá péireáilte cheana buailte.
- **Cén bealach atá in úsáid?** Taispeánann an cárta an bhfuil d’fhón ceangailte thar Wi-Fi, Tailscale nó Cloudflare faoi láthair, nó cathain a bhí sé ann go deireanach. I ngach ceann de na trí fhuinneog ríomhaire.
- De ghnáth fágann tú é seo mar atá. Níl seoladh eile de dhíth ach do Tailscale nó don dara líonra, agus fiafraíonn an clár sula n-athraíonn sé. Níl Cloudflare ar an liosta seo mar aimsíonn an fón an bealach sin leis féin. (2.2.3)

### Péireáil fón ó áit ar bith (2.7.2)

- **Níl líonra baile de dhíth:** taispeánann *Socruithe → Cianrialtán fóin → Sa bhaile agus ar an mbóthar* cód QR. Scan leis an aip fóin é, thar shonraí móibíleacha, i Wi-Fi eile nó agus VPN air. Go dtí seo bhí ar fhón a bheith sa Wi-Fi céanna uair amháin.
- **Cuireadh, ní máistireochair:** ligeann an cód QR fón amháin isteach, ar feadh 10 nóiméad, agus ní féidir leis aon rud eile a dhéanamh. Is féidir an dá uimhir a shocrú. Níl an cód péireála comhroinnte ann. Faigheann an fón a eochair féin láithreach, mar sin is féidir leat cearta a thabhairt dó agus é a logáil amach mar aon cheann eile.
- **Tugtar a ainm ar an VPN:** nuair nach bhfreagraíonn an ríomhaire agus tá VPN air, deir an aip fóin é anois agus insíonn sí duit cad a chabhraíonn, in ionad “níl teacht air” amháin.
- **Cad a theastaíonn uaidh:** an bosca poist i do chuntas Cloudflare féin. Insíonn an ríomhaire duit má tá do cheann féin róshean agus má tá gá é a shocrú uair amháin eile.

### Is féidir le fón fón eile a thabhairt isteach (2.8.8)

- **Ní gá do dhuine ar bith a bheith ag an ríomhaire:** taispeánann fón riarthóra cód QR faoi *Bainistigh fóin → Péireáil fón eile*. Scanann an fón eile é, nó seolann tú mar nasc é. Oibríonn sé ó áit ar bith, trí do bhosca poist Cloudflare féin.
- **Cinneann tusa cad a bhfuil cead ag an gceann nua a dhéanamh:** féachaint amháin nó rialú, cé chomh fada atá an cód QR bailí agus cé mhéad fón a ligeann sé isteach. Ní dhéanann sé riarthóir riamh; déanann tú é sin ina dhiaidh sin sa liosta. Má chailleann an fón a thug cuireadh a chearta riarthóra, tá a chód QR neamhbhailí láithreach.
- **Cad a theastaíonn uaidh:** an leagan seo ar an ríomhaire agus ar an bhfón riarthóra, agus an bosca poist. Teastaíonn leagan 2.7.2 nó níos déanaí ón bhfón nua.

### Liosta na bhfón: cén aois atá ag nuashonrú slándála Android? (2.9.4)

- **Fíoraois fóin Android:** ní deir Pixel riamh ach “Android 17”, tar éis nuashonruithe móra féin. Taispeánann liosta na bhfón péireáilte ar an ríomhaire dáta an nuashonraithe slándála anois freisin. Ní sheolann an aip fóin é ach chuig do ríomhaire, agus arís tar éis gach nuashonraithe.
- **Seasann fóin dhéanacha amach:** má tá an nuashonrú níos sine ná 90 lá, feictear ⚠ in aice leis. Is féidir leat líon na laethanta a shocrú (“Marcáil nuashonruithe slándála níos sine ná an líon seo laethanta”) nó an dáta a mhúchadh (“Taispeáin dáta an nuashonraithe slándála d’fhóin Android”), an dá cheann faoi *Cianrialtán fóin → Casta*. Teastaíonn an leagan seo ón aip ar an bhfón freisin.

### An bealach eile: Tailscale (VPN)

Suiteáil [Tailscale](https://tailscale.com/) ar an ríomhaire agus ar an bhfón agus úsáid an seoladh atá marcáilte *Tailscale* (100.x.x.x). Ná hoscail port i do ródaire.

**Ní chabhraíonn Proton VPN & a leithéid anseo:** treoraíonn siad d’fhón chuig an idirlíon, ní chuig do ghléasanna féin, agus ní ritheann Android ach VPN amháin ag an am. Ceanglaíonn Tailscale (saor in aisce d’úsáid phríobháideach) do ghléasanna féin go díreach agus go criptithe.

Forbróirí: tá cur síos ar an API in [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Cóisir bheag nuair a shroicheann d’am imeartha iomlán sprioc, ar an ríomhaire agus ar an bhfón (3.0.7)

- **Ní tharlaíonn 20,000 uair ach uair amháin:** nuair a shroicheann d’am imeartha iomlán sprioc, deir an ríomhaire agus an aip fóin é. Ceiliúrtar gach sprioc uair amháin go beacht, tar éis atosú freisin. Má chuaigh tú thairis suas le 7 lá roimh an nuashonrú seo, déantar an chóisir ina dhiaidh sin.
- **Ní théann sí sa bhealach ort:** nóta beag leis an gcnaipe “Taispeáin an pictiúr”, agus sin uile. Fanann sí fad atá tú féin ag imirt, agus san oíche go dtí an mhaidin.
- **Pictiúr le roinnt:** d’uaireanta, na laethanta gan sos, an dáta agus líon na gcluichí, leathan, cearnach nó ina sheasamh. Ar an ríomhaire sábhálann nó cóipeálann tú é, ar an bhfón roinneann tú é. Fanann sé ar do ghléas go dtí go ndéanann tú sin. Coinnítear gach sprioc sroichte faoi *Spriocanna sroichte*.

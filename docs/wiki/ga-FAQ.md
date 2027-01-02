# Ceisteanna coitianta agus fabhtcheartú

## Ceisteanna

**An féidir toirmeasc a chur orm?**
Is ionann idláil féin agus an rud a fheiceann Steam nuair a ritheann cluiche sa chúlra. Tá VAC Valve le haghaidh caimiléireachta i gcluichí ilimreora – sin an fáth a bhfuil cluichí frith-chaimiléireachta eisiata de réir réamhshocraithe. D’fhéadfadh díghlasáil éachtaí rialacha cluichí aonair a bhriseadh. Ná húsáid é ach le do chuntas féin, ar do phriacal féin.

**An gá go mbeadh an cluiche suiteáilte?**
Ní gá. Níl ach cluiche suiteáilte *amháin* úsáideach, mar faightear a `steam_api64.dll` ar iasacht – agus níl fiú é sin de dhíth a thuilleadh ó 0.7.3 (`steamclient64.dll` Steam féin).

**An féidir liom imirt mar is gnách idir an dá linn?**
Is féidir. Ó 0.7.2 téann an idláil ar sos fad a imríonn tú féin. D’fhéadfadh Steam an cluiche idláilte a thaispeáint mar “ag imirt” do chairde. Ó 1.5.2 freisin fad a imríonn tú ar ghléas eile, m.sh. Steam Deck.

**An féidir liom roinnt cuntas Steam a úsáid?**
Is féidir, ó 1.5.9: athraíonn *Socruithe → Cuntais Steam* idir cuntais a bhfuil cuimhne ag Steam orthu cheana, gan phasfhocal. Ní bhíonn ach cuntas amháin logáilte isteach ag an am, mar sin ní idlálann ach ceann amháin ag an am.

**Cén fáth 30 cluiche agus nach mó?**
Ceadaíonn Steam 32 ag an am céanna in aghaidh an chuntais. Fágann 30 áit duitse.

**An gá don ríomhaire fanacht air?**
Is gá, ní chomhairtear am imeartha ach fad atá an clár ag rith. Stop agus lean ar aghaidh am ar bith – sábháiltear an dul chun cinn.

**Tá deireadh le clár Flutter don ríomhaire**
Is é v2.2.8 a leagan deireanach agus fanann sé ar fáil ar [leathanach dá chuid féin](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Leanann cóip shuiteáilte ag obair ach ní fhaigheann sí nuashonruithe a thuilleadh. Roinntear socruithe agus dul chun cinn: suiteáil an clár ón eisiúint seo agus lean ar aghaidh. Fanann na haipeanna fóin agus tagann siad le gach eisiúint.

**Cá ndeachaigh an clár nuair a dhún mé é?**
Le *Cnaipe X na fuinneoige: Lean ag rith in aice leis an gclog* leanann sé ag idláil agus suíonn sé mar dheilbhín beag sa limistéar fógraí ag bun ar dheis den tascbharra (taobh thiar den saighead ^ b’fhéidir). Cliceáil air don fhorbhreathnú, úsáid an roghchlár chun an fhuinneog a oscailt arís nó *Scoir*. Athraigh é faoi *Socruithe → Breiseanna*.

**D’aimsigh mé fabht / fadhb slándála.**
Fabhtanna: scríobh chugainn, féach [Cabhair agus teagmháil](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/ga/SUPPORT.md). Fadhbanna slándála: tuairiscigh go príobháideach iad, féach an [polasaí slándála](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/ga/SECURITY.md).

**An féidir liom fiafraí de Claude, ChatGPT nó AI eile faoin dul chun cinn?**
Is féidir: *Socruithe → Cúntóirí AI (MCP)*, féach [Cúntóirí AI](ga-AI-Assistants).

**Cé na teangacha a labhraíonn an clár?**
Labhraíonn clár Python 17: Béarla, Gearmáinis, Fraincis, Spáinnis, Iodáilis, Portaingéilis (an Bhrasaíl), Ollainnis, Polainnis, Rúisis, Úcráinis, Tuircis, Seapáinis, Sínis (Simplithe agus Traidisiúnta), Cóiréis, Araibis agus Hiondúis (1.4.0). Le *Socruithe → Teanga: Uathoibríoch / Córas* leanann sé teanga taispeána Windows agus úsáideann sé Béarla má tá an teanga sin ar iarraidh. Bíonn athrú i bhfeidhm tar éis atosaithe. **Athraigh d’intinn am ar bith:** faoi “Socruithe → Teangacha → Bainistigh teangacha” faigheann tú tuilleadh teangacha le cliceáil amháin nó baineann tú na cinn nach bhfuil uait, gan Setup nua agus gan riarthóir. Faightear teanga atá roghnaithe ach ar iarraidh leis féin; is féidir é sin a mhúchadh. (3.6.0) **41 theanga in ionad 17:** labhraíonn an clár Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو freisin anois. Labhraíonn na haipeanna do Android agus iPhone agus an eisínteacht bhrabhsálaí iad freisin, agus tá a README féin ag gach teanga. (3.6.3) **Cuir isteach é agus tá sé ann:** cuir comhad teanga isteach in `languages` nó cló isteach in `fonts`, agus is féidir leat é a roghnú tar éis an chéad tosaithe eile. Scrios é agus tá sé imithe. Ní gá aon rud eile a athrú. (3.6.5)

## Fadhbanna

| Fadhb | Réiteach |
|---|---|
| Dhá Live Activity ar an iPhone, agus ceann acu reoite | Oscail an aip uair amháin, ansin imíonn an seancheann. (3.9.9) |
| Ceannaigh cártaí atá ar iarraidh: praghas anaithnid | Léann an ríomhaire praghsanna gach tacair chomhoiriúnaigh anois beagán ar bheagán, bíodh an fón oscailte nó ná bíodh. Cuireann sé na ceisteanna mall go leor do Steam, mar sin tógann liosta fada roinnt uaireanta, agus tar éis atosaithe leanann sé ar aghaidh ón áit ar stop sé. (3.9.8) |
| Ní féidir an fhuinneog a bhogadh tar éis do mhonatóir a bheith casta air | Tagann sí ar ais léi féin tar éis thart ar thrí shoicind. Mura dtagann: Esc, ansin Windows + saighead ar chlé. (3.9.4) |
| Clúdaíonn an fhuinneog an scáileán iomlán | **Fág an lánscáileán** – Ar ais go dtí an fhuinneog: an cnaipe seo, F11, Esc, déchliceáil ar an mbarra teidil, nó tarraing an barra teidil. (3.7.7) |
| Ní thaispeánann an tástáil aon rud i Steam | An bhfuil Steam ag rith agus logáilte isteach? An t-úsáideoir Windows céanna? Féach sa chluaisín 📜 Loga. |
| “Steam init failed” (cód scoir 3) | Níl Steam ag rith, nó diúltaíonn an cluiche seo é (roinnt cluichí). Scipeáiltear é. |
| “DLL problem” (cód scoir 2) | Níor aimsíodh `steamclient64.dll` Steam → seiceáil fillteán Steam sna Socruithe, nó athraigh `steam_library` go `game` agus suiteáil cluiche beag Steam ar bith. |
| ~600 cluiche amháin in ionad gach ceann | Nuashonraigh go 0.5.4+ (codanna nua appinfo Steam). Cuir eochair API leis le haghaidh cruinneas iomlán. |
| Tá cuma ró-ard ar na hamanna imeartha | Taispeáint amháin – deisithe in 0.7.9. Tá uimhir Steam féin ceart. |
| Pacáistí saor in aisce: “rate limited” | Teorainn Steam (≈30 in aghaidh 90 nóim). Fanann an clár leis féin. |
| Pacáistí saor in aisce: HTTP 403 | Tá bac ar an bpacáiste do do chuntas/réigiún; scipeáiltear é. Má theipeann ar *gach ceann*: logáil isteach arís. |
| Dúnann fuinneog na logála isteach láithreach | Nuashonrú Edge/Chrome; bain triail eile as, nó brabhsálaí eile. |
| Reonn an fhuinneog ag *Seiceáil le haghaidh nuashonruithe* (Python, 1.2.5–1.4.3) | Deisithe in 1.4.4. Suiteáil 1.4.4 uair amháin leis an Setup Windows ó leathanach na heisiúna (ní trí fhuinneog an nuashonraithe). |
| Tosaíonn seiceáil phróifíl Steam arís ag mo leabharlann arís agus arís eile | Deisithe in 1.4.6: fanann freagraí úr ar feadh 7 lá ar a laghad. Taispeánann *Téamaí & socruithe → Taisce & catalóg Steam* ③ an dá chéim. |
| Líon éachtaí ró-ard le linn ritha (Python, suas go 2.1.7) | Deisithe in 2.1.8. Níor taispeánadh ach an uimhir mhícheart, níor díghlasáladh aon rud breise. |
| Níl ach cúpla dosaen iontráil sa taisce “App details” | Gnách: ní líonann sé ach ar éileamh agus pacáistí saor in aisce á n-éileamh, d’aipeanna nach féidir le catalóg Steam a fhreagairt. |
| Ní féidir leis an bhfón ceangal | An Wi-Fi céanna? Ceadaithe ag an mballa dóiteáin? Cianrialtán casta air? An seoladh ceart (ní 127.0.0.1)? Ar an mbóthar: *Ar an mbóthar: thar Cloudflare (gan VPN)* / Tailscale. |
| Tugann an brabhsálaí rabhadh faoin teastas | Táthar ag súil leis (teastas féindéanta). Lean ar aghaidh uair amháin. |
| Tugann Defender / SmartScreen / frithvíreas rabhadh (“Trojan”, “Wacatac”) | Aláram bréige: níl síniú cóid ar an gclár agus tá sé pacáilte le PyInstaller. Ná híoslódáil ach ó leathanach oifigiúil na nEisiúintí agus cuir i gcomparáid leis an SHA-256 a thaispeántar ansin. Ansin *Ceadaigh* é i Windows Security agus tuairiscigh é ag [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: “app is damaged” | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Logaí

Cluaisín 📜 Loga → *Oscail an comhad loga*. Socraigh an leibhéal go *Gach rud* (`debug_log_level: all`) chun gach céim a fheiceáil. Folaítear rúin go huathoibríoch, mar sin is féidir leat sleachta as an loga a sheoladh linn, féach [Cabhair agus teagmháil](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/ga/SUPPORT.md).

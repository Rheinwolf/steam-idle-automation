# Líne na n-orduithe & mód freastalaí ⌨️

Tosaigh, stop agus coinnigh súil ar gach rud trí orduithe a chlóscríobh, nó lig don chlár rith gan fuinneog, mar shampla ar fhreastalaí baile. Caithfidh Steam a bheith ag rith ansin agus logáilte isteach. Ní féidir ach leis an ríomhaire seo agus le do chuntas úsáideora é a úsáid.

Smaoinigh ar an bhfuinneog mar phainéal ionstraimí cairr. Is í líne na n-orduithe an eochair chianda, agus is é an mód freastalaí an t-inneall céanna gan phainéal.

> Clár Python amháin (ó 1.5.5), Windows, macOS agus Linux. Úsáideann sé na socruithe céanna agus an dul chun cinn céanna leis an bhfuinneog.

## Cá bhfuil an t-ordú?

Taispeánann *Socruithe → Líne na n-orduithe & mód freastalaí* an líne bheacht do do ríomhaire. Go ginearálta:

| | Ordú |
|---|---|
| Windows (i bhfillteán an chláir) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (ón gcód foinse) | `python -m steam_idle.cli status` |

## Orduithe

| Ordú | Cad a dhéanann sé |
|---|---|
| `steam-idle status` | taispeánann sé cad atá ag rith, cé chomh fada is atá sé agus cathain a bheidh sé déanta |
| `steam-idle start playtime` | tosaíonn sé am imeartha |
| `steam-idle start achievements --yes` | tosaíonn sé díghlasáil éachtaí, le `--yes` amháin |
| `steam-idle stop` | stopann sé feidhm amháin nó gach rud |
| `steam-idle game 220` | tosaíonn sé cluiche aonair, nó stopann sé é nuair atá sé ag rith |
| `steam-idle slots 10` | idlálann sé 10 gcluiche ag an am céanna |
| `steam-idle list` | liostaíonn sé na cluichí; freisin `running`, `open`, `done`, `checked` |
| `steam-idle log` | taispeánann sé na línte loga is déanaí |
| `steam-idle remote on` | casann sé an cianrialtán fóin air, taispeánann sé seoladh, cód agus cód QR |
| `steam-idle relay show` | cianrialtán fóin ar an mbóthar: freisin `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | cód QR a phéireálann fón ó áit ar bith (`--no-qr`: an nasc amháin) |
| `steam-idle notify-test` | teachtaireacht tástála chuig Discord, Telegram, Home Assistant nó do sheoladh féin (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | liostaíonn sé na fóin phéireáilte; freisin `role`, `rename` agus `remove` do cheann aonair |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | liostaíonn sé socruithe, nó athraíonn sé ceann |
| `steam-idle check` | seiceálann sé Steam, an logáil isteach agus an fillteán sonraí |
| `steam-idle quit` | cuireann sé deireadh leis an mód freastalaí agus dúnann sé a chluichí go glan |

Priontálann `--json` an freagra do scripteanna, míníonn `--help` gach ordú.

## Cóid scoir do scripteanna

| Cód | Brí |
|---|---|
| 0 | déanta |
| 1 | diúltaithe, nó tharla earráid |
| 2 | ordú mícheart |
| 3 | níl an fhuinneog ná an mód freastalaí ag rith |
| 4 | níl Steam ann nó níl aon duine logáilte isteach |
| 5 | tá an clár ag rith cheana |

## Mód freastalaí: gan fuinneog ar bith

Caithfidh Steam a bheith oscailte agus logáilte isteach ar an ríomhaire seo. Ansin:

```bash
steam-idle serve playtime
```

Tagann gach rud eile ó na socruithe; liostaíonn `steam-idle serve --help` na roghanna do rith aonair. Má dhúnann Steam nó má logálann sé amach, téann an freastalaí ar sos agus leanann sé ar aghaidh leis féin ina dhiaidh sin. Cuireann *Ctrl+C* nó `steam-idle quit` deireadh leis go glan.

Tosaíonn `steam-idle serve playtime --playlist "Name"` seinmliosta de réir a ainm. Ní thógann `paid` ach cluichí íoctha, tógann `library` an leabharlann iomlán. (2.0.8) Ní thógann `free` ach cluichí saor in aisce, tógann `free-first` agus `paid-first` cineál amháin i ndiaidh an chinn eile. Imríonn `touch` gach cluiche ar feadh cúpla nóiméad. (3.0.3)

Tosaigh leis féin ar Linux: sábháil é seo mar `~/.config/systemd/user/steam-idle.service`, ansin rith `systemctl --user enable --now steam-idle`.

```ini
[Unit]
Description=Steam Idle Automation

[Service]
ExecStart=%h/.local/bin/steam-idle serve playtime
Restart=on-failure
TimeoutStopSec=60

[Install]
WantedBy=default.target
```

## Docker 🐳

1. Íoslódáil [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) agus tosaigh é le `docker compose up -d`.
2. Taispeánann `docker compose logs` pasfhocal fhuinneog an bhrabhsálaí.
3. Oscail `http://localhost:6080/vnc.html`, aontaigh le suiteáil Steam agus logáil isteach tú féin, le “Remember me”. Ní dhéanann an clár na céimeanna seo duit riamh agus ní fheiceann sé do phasfhocal riamh.
4. As seo amach oibríonn sé leis féin. Féach le `docker compose exec steam-idle steam-idle status`.
5. Nuashonrú: `docker compose pull && docker compose up -d`. Fanann Steam, an logáil isteach agus an dul chun cinn san imleabhar.

## Cad nach n-oibríonn

- **Gan tástáil le fíorchuntas:** tá tosú, fuinneog Steam, leathanach logála isteach agus stopadh glan tástáilte sa choimeádán. Níl logáil isteach ná idláil ansin tástáilte, mar níl cuntas Steam ag meaisín tástála na bhforbróirí.
- Gan Steam ní oibríonn aon rud: caithfidh Steam féin a bheith ag rith agus logáilte isteach, ar fhreastalaí freisin. Uaireanta teastaíonn logáil isteach nua ó Steam, ansin caithfear céim 3 a dhéanamh arís.
- Teastaíonn an fhuinneog ó Phacáistí saor in aisce agus ó chártaí trádála, mar úsáideann siad logáil isteach sa bhrabhsálaí.
- Teastaíonn próiseálaí x86-64 ón íomhá. Ní féidir le Raspberry Pi í a rith.
- Tógann Steam a bhosca gainimh féin, mar sin teastaíonn `seccomp=unconfined` ón gcoimeádán (ar Ubuntu 24.04 freisin `apparmor=unconfined`). Fágann sé sin ballaí an choimeádáin beagán níos tanaí.

## Sábháilteacht

- Ní féidir ach leis an ríomhaire seo agus le do chuntas úsáideora líne na n-orduithe a úsáid.
- Teastaíonn `--yes` gach uair chun éachtaí a dhíghlasáil agus is féidir é a chosc go hiomlán sna socruithe.
- Ná hoscail port 6080 don idirlíon riamh: suíonn cibé duine a thagann isteach os comhair do chuntais Steam. Ó ríomhaire eile úsáid `ssh -L 6080:localhost:6080 user@server`.
- Ní thaispeántar eochracha ná pasfhocail riamh. Iontráil ceann le `steam-idle config set KEY --stdin`, ionas nach dtéann sé isteach i stair na n-orduithe.

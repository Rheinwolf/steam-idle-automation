# Einstellungen – Nachschlagewerk

Alle Einstellungen liegen in `config.json` im Datenordner. Der Name in `code` ist der Schlüssel in der Datei.

Auf einem breiten Bildschirm zeigt die Einstellungsseite ihre Gruppen in bis zu drei Spalten: Python ab etwa 2100 px Fensterbreite (zwei ab 1300 px). Schmalere Fenster behalten eine Spalte.

## Allgemein
| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `api_key` | leer | Steam-Web-API-Key (optional, 32 Zeichen) |
| `steam_id` | auto | deine 17-stellige SteamID64 |
| `language` | auto | Programmsprache: leer = Systemsprache (sonst Englisch) oder einer von `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; gilt nach einem Neustart (1.4.0) |
| `language_autofetch` | an | Fehlende Sprachen automatisch holen. Die gewählte Sprache, eine nach einem Update veraltete und die Sprache eines Handys, das danach fragt. Ausgeschaltet nur, wenn du es sagst. (3.6.0) |
| `setup_show` | `first` | Einrichtungsassistenten zeigen: `first` (Nur beim ersten Mal), `always` (Bei jedem Start), `never` (Nie). Er geht die wichtigsten Einstellungen Schritt für Schritt durch. Beim Autostart und nach einem Update öffnet er sich nie von selbst. (2.9.1) |
| `steam_path` | auto | Steam-Ordner |
| `steam_library` | `steamclient` | `steamclient` = Steams eigene `steamclient64.dll` (empfohlen); `game` = Debug: `steam_api64.dll` eines Spiels, sonst Steams eigene. Das alte `auto` wird zu `steamclient` |
| `check_updates` | an | `update_mode` = `off`: Trotzdem nach neuen Versionen suchen und nur Bescheid sagen |
| `update_mode` | `load` | Automatische Updates: `off` = Aus, `load` = Nur laden und Bescheid sagen, wenn das Update bereitsteht (empfohlen), `auto` = Von selbst installieren, laufende Spiele laufen weiter (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Beim Programmstart nach Updates suchen / Während es läuft, nach Updates suchen: `every` = Immer wieder in einem Abstand (empfohlen), `push` = Sobald eine Version erscheint (Push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Suchen alle (1–999) / Einheit: `minutes` = Minuten, `hours` = Stunden, `days` = Tage, `weeks` = Wochen, `months` = Monate (30 Tage) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: zur Sicherheit trotzdem suchen alle (Stunden) / Push: nach der Nachricht zufällig warten, höchstens (Sekunden) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Guter Moment: `unused` = Wenn ich das Programm eine Weile nicht benutze (empfohlen), `away` = Wenn niemand am PC ist (keine Maus, keine Tastatur), `no_games` = Wenn hier gerade kein Spiel läuft, `start` = Nur direkt nach dem Programmstart, `now` = Sofort, sobald es geladen ist / So lange unbenutzt abwarten (Minuten) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Nur zu bestimmten Uhrzeiten installieren / Von (Uhr, 0 bis 23) / Bis (Uhr, 0 bis 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | So lange vorher ankündigen (Sekunden, 0 = gar nicht) / „Später“ heißt: wieder nach (Stunden) / Danach Bescheid sagen, was installiert wurde (1.7.7) |
| `qt_update_note` | `system` | Update-Hinweise zeigen: `system` = Als Windows-Benachrichtigung, `window` = Im Programmfenster, `both` = Beides. Behält Windows die Benachrichtigung für sich (ausgeschaltet, Fokus-Sitzung), erscheint sie im Fenster. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Update-Knopf in der Titelleiste / Changelog-Knopf in der Titelleiste (2.3.5) |
| `qt_title_click` | `now` | Klick auf „Update auf v…“: `now` = Aktualisiert sofort, `window` = Zeigt erst, was neu ist (2.3.5) |
| `qt_update_card` | true | Kleine Karte, solange das Fenster für ein Update weg ist. Sagt, dass gerade ein Update läuft. Kommt nicht, wenn das Fenster versteckt oder minimiert war. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Nur Versionen installieren, die mindestens so lange draußen sind (Stunden) / Zwischen zwei automatischen Updates mindestens so lange warten (Stunden) (1.7.7) |
| `update_unfinished` | `previous` | Wenn die neueste Version noch gebaut wird: `previous` = Neueste fertige Version nehmen (empfohlen), `wait` = Auf die neueste Version warten, `early` = Nehmen, sobald die Datei für diesen PC da ist (1.7.1) |
| `update_pending_minutes` | 15 | Während eine Version gebaut wird, nachsehen alle (Minuten) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Sprache des Änderungsprotokolls ("" = Wie das Programm) / Änderungsprotokoll: auch die Handy-App zeigen / Änderungsprotokoll: auch die Zeilen über neue Tests zeigen (1.7.1) |
| `update_back_updates` | "stay" | Automatische Updates nach einem Downgrade: `stay` = Aus, aber über neue Versionen Bescheid sagen / `quiet` = Aus, und auch nicht nach neuen Versionen suchen / `keep` = So lassen, wie sie sind (holt eventuell sofort wieder die neueste Version) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Vor einem Downgrade Einstellungen und Listen kopieren / So viele dieser Kopien behalten, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Ein selbst gestartetes Setup darf das Programm im laufenden Betrieb aktualisieren: Spiele laufen weiter, das Programm startet von selbst neu. Aus: Das Setup fragt und beendet das Programm zuerst, wie bisher. Die Spiele stoppen dann. / Höchstens so lange auf das Setup warten (Minuten), 1–60 (1.7.3) |
| `autostart` | aus | mit dem PC starten (ein Anmelde-Eintrag pro Version) |
| `autostart_resume` | an | nach einem Neustart die Modi fortsetzen, die liefen |
| `autostart_minimized` | an | beim Start mit dem PC minimiert starten |
| `autostart_delay` | 60 | Sekunden Wartezeit nach der Anmeldung vor dem Fortsetzen (0–900); wartet auch auf Steam |
| `start_order` | `staged` | `staged` = erst Fenster und Übersicht, der Rest nacheinander, `together` = alles auf einmal (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: Sekunden Wartezeit, wenn die Übersicht steht (0–120) |
| `start_pause_seconds` | `2` | `staged`: Sekunden Pause zwischen zwei Teilen (0–60) |
| `start_limit_seconds` | `90` | `staged`: nach so vielen Sekunden auch ohne Übersicht weiter (10–600) |
| `start_pages` | `quiet` | Seiten hinter der Übersicht: `quiet` = In einem ruhigen Moment nach dem Start bauen (empfohlen) · `needed` = Erst wenn ich sie öffne (spart Arbeitsspeicher) · `together` = Alle, bevor das Fenster erscheint (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: So lange muss die Maus ruhen, bevor die nächste Seite kommt (Sekunden) (0–30) (2.5.6) |
| `close_action` | fragen | was das X des Fensters tut: `ask` (fragen), `tray` (neben der Uhr weiterlaufen) oder `quit` (beenden) |
| `minimize_to_tray` | aus | der Minimieren-Knopf versteckt das Fenster ebenfalls neben der Uhr |
| `tray_always` | an | Symbol neben der Uhr immer zeigen, solange das Programm läuft (1.8.7) |
| `tray_keep_shown` | an | Symbol in den Taskleisten-Einstellungen eingeschaltet lassen (2.7.0) |
| `remember_window` | an | auf demselben Monitor, an derselben Stelle und in derselben Größe öffnen, maximiert/Vollbild wie zuletzt |
| `stop_all_buttons` | `both` | Knöpfe im Fenster (1.9.7): `both` = Beide (empfohlen) / `stop` = Nur „Alles stoppen“ / `quit` = Nur „Alles stoppen und beenden“ / `none` = Keine (im Menü neben der Uhr bleiben sie) |
| `stop_all_hold` | `manual` | Automatische Starts danach: `manual` = Ruhen, bis ich selbst etwas starte (empfohlen) / `minutes` = Ruhen eine feste Zeit lang / `none` = Sofort wieder erlaubt (ein Zeitplan kann neu starten) |
| `stop_all_hold_minutes` | 60 | Minuten Ruhe |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Was „Alles stoppen“ anhält: `playtime` = Spielzeit / `achievements` = Achievements / `free` = Free Packages / `cards` = Sammelkarten / `tools` = Markt, Keys und Lizenz-Aufräumen / `events` = Event-Helfer / `pictures` = Laden der Store-Bilder / `scans` = Suchläufe (Katalog, Gratis-Liste, Preise, Wunschliste) |
| `stop_all_ask` | `never` | Vor dem Stoppen nachfragen: `never` = Nie, ein Klick genügt (empfohlen) / `running` = Nur wenn gerade etwas läuft / `always` = Immer |
| `stop_quit_ask` | `never` | Vor dem Stoppen und Beenden nachfragen: `never` = Nie, ein Klick genügt (empfohlen) / `running` = Nur wenn gerade etwas läuft / `always` = Immer |
| `stop_quit_wait_seconds` | 15 | Sekunden zum sauberen Beenden der Spiele |
| `stop_quit_resume` | an | Der nächste Autostart macht mit dem weiter, was lief |
| `stop_quit_server` | an | Auch einen Server-Modus im Hintergrund beenden |
| `ui_window` | `qt` | Python (1.5.8 bis 2.2.7): welches Fenster aufging. Seit 2.2.8 ohne Wirkung, es gibt nur noch das Qt-Fenster |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): Design, eigene Farben und das umlaufende Licht (Ort, Art, Farben, Tempo, Breite …) |
| `rgb_sync` (2.0.9) | aus | Python: PC-Beleuchtung mit der App synchronisieren. Experimentell: noch nicht mit echten RGB-Geräten getestet. Ob es bei dir klappt oder nicht, schreib uns bitte ein GitHub-Issue. |
| `rgb_source` | `auto` | Verbindung: `auto` = Automatisch: OpenRGB, sonst Windows, `openrgb` = Nur OpenRGB, `windows` = Nur Windows Dynamic Lighting |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Adresse des OpenRGB-Servers / Port des OpenRGB-Servers |
| `rgb_effect` | `app` | Effekt: `app` = Wie im Fenster, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Farben: `app` = Wie im Fenster, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Wie sich das Licht verteilt: `device` = Jedes Gerät zeigt eine ganze Runde, `chain` = Ein Licht läuft durch alle Geräte, `same` = Alle Lampen in derselben Farbe |
| `rgb_when` | `always` | Wann der PC leuchtet: `always` = Immer, `window` = Nur solange dieses Fenster vorne ist, `games` = Nur solange Spiele laufen |
| `rgb_brightness` | 100 | Helligkeit (Prozent), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Sekunden pro Runde (0 = wie im Fenster) / Bilder pro Sekunde (30 empfohlen) |
| `rgb_reverse` / `rgb_restore` | aus / an | Andersherum laufen / Danach die alte Beleuchtung zurückholen |
| `rgb_skip` | [] | Geräte, die mitmachen: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): flüssiges Scrollen, Halt auf ganzen Zeilen, Zeilen pro Mausrad-Raste, Zeilenhöhe, Textgröße |
| `qt_font` | `""` | Schriften – Schrift für Text (3.6.1) |
| `qt_font_title` | `""` | Schriften – Schrift für Überschriften (3.6.1) |
| `qt_font_list` | `""` | Schriften – Schrift für Listen (3.6.1) |
| `qt_font_mono` | `""` | Schriften – Schrift für Code und laufende Ziffern (3.6.1) |
| `font_folders` | `[]` | Schriften – Eigene Ordner (3.6.1) |
| `font_web` | an | Schriften – Freie Schriften zum Laden zeigen (3.6.1) |
| `font_shuffle` | `false` | Schriften – Schrift zufällig wechseln (3.6.6) |
| `font_shuffle_every` | `1` | Schriften – Wechsel alle (3.6.6) |
| `font_shuffle_unit` | `"days"` | Schriften – Einheit (3.6.6) |
| `font_shuffle_from` | `"program"` | Schriften – Aus welchen Schriften (3.6.6) |
| `font_shuffle_parts` | `"one"` | Schriften – Was wechselt (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Schriften – Welche Arten (3.6.6) |
| `font_shuffle_start` | `false` | Schriften – Auch bei jedem Programmstart (3.6.6) |
| `font_shuffle_fair` | `true` | Schriften – Keine zweimal, bevor alle dran waren (3.6.6) |
| `font_shuffle_tell` | `true` | Schriften – Kurz sagen, welche Schrift jetzt schreibt (3.6.6) |
| `font_favourites` | `[]` | Schriften – Favoriten (3.6.6) |
| `font_sample` | `""` | Schriften – Dein Testtext (3.6.6) |
| `font_sample_size` | `22` | Schriften – Dein Testtext (px) (3.6.6) |
| `font_sample_list` | `false` | Schriften – Auch in der Liste (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): Zoom der Listen und des ganzen Fensters in Prozent, Menü mit Namen |
| `qt_zoom_snap` | `true` | Zoomstufen rasten auf ganze Zeilen ein (empfohlen) (3.0.5) |
| `qt_zoom_rows` | `1` | Zeilen mehr oder weniger je Zoomstufe (1 empfohlen), 1–5 (3.0.5) |
| `review_top` | 8 | Jahresrückblick: Spiele auf der Einsatzliste (3–12) (Python, 1.9.8) |
| `review_ach_runs` | an | Jahresrückblick: Läufe mitzählen, die nur Achievements freischalten (Python, 1.9.8) |
| `review_names` | an | Jahresrückblick: Spielnamen zeigen (auch in gespeicherten Bildern) (Python, 1.9.8) |
| `review_humor` | an | Jahresrückblick: Zeugnis mit Augenzwinkern (Python, 1.9.8) |
| `review_animate` | an | Jahresrückblick: Blätter und Stempel bewegen sich (Python, 1.9.8) |
| `review_remind` | an | Jahresrückblick: Rund um Silvester darauf hinweisen (Python, 1.9.8) |
| `review_steam` | an | Jahresrückblick: Seite mit den Zahlen von Steam Replay. Fragt Steam nach deinem Replay, wenn du den Jahresrückblick öffnest. Gespeichert wird davon nichts. (2.6.8) |
| `review_steam_compare` | an | Jahresrückblick: Eigene Zahlen der App danebenstellen (2.6.8) |
| `review_steam_months` | an | Jahresrückblick: Stunden pro Monat, von Steam gezählt (2.6.8) |
| `review_steam_top` | 5 | Jahresrückblick: Meistgespielt, von Steam gezählt (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Jahresrückblick: Seite von Steam öffnen: `browser` = im Browser, `steam` = in Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / an | Python: Gefühl beim Gleiten: `direct` = Startet sofort, endet sanft (empfohlen), `soft` = Startet und endet sanft / Gezeichnete Zeilen bereithalten (flüssigeres Scrollen, empfohlen) (1.7.2) |
| `row_numbers` | an | Python: Zeilen der Spielelisten durchnummerieren (nur Orientierung beim Scrollen, sortiert nichts) (1.7.6) |
| `test_appid` | 480 | Spiel für den Test-Knopf |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | an / aus / aus | Vor dem Wechsel fragen / Anmeldenamen anzeigen / Auch Konten ohne gemerkten Login erlauben (Steam fragt dann nach dem Passwort) |
| `account_after` | `none` (`same`, `last`) | Steam-Konten – Nach dem Wechsel: `none` = Nichts starten, `same` = Weitermachen, was vorher lief, `last` = Starten, was auf diesem Konto zuletzt lief |
| `account_parts` | `lists, free, targets, library` | Für jedes Konto getrennt: `lists` = Erledigte Spiele, `free` = Verlauf der Free Packages, `targets` = Spielzeit- und Achievement-Einstellungen, `library` = Ausschlüsse und Bibliotheksfilter |
| `account_start_steam` / `account_silent` / `account_go_online` | an / an / an | Steam danach wieder starten / Steam minimiert starten / Offline-Modus von Steam für das Konto ausschalten |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | aus / 60 / 120 / 10 | Steam hart beenden, wenn es sich nicht schließt (Cloud-Spielstände können unvollständig sein) / Sekunden, bis Steam geschlossen sein muss / Sekunden, die auf die Anmeldung gewartet wird / Sicherungen behalten (0 = alle) |
| `shots_show` | `all` | Screenshots: `all` = Alle Bilder, `local` = Nur nicht hochgeladene, `uploaded` = Nur hochgeladene, `unlisted` = Nur in Steams Liste fehlende |
| `shots_sort` | `newest` | Screenshots – Reihenfolge: `newest` = Neueste zuerst, `oldest` = Älteste zuerst, `largest` = Größte zuerst, `smallest` = Kleinste zuerst |
| `shots_double` / `workshop_double` | `open` / `web` | Doppelklick: `open` = Öffnen, `folder` = Ordner öffnen, `steam` = Steams Screenshot-Manager / `web` = Workshop-Seite, `steam` = In Steam öffnen, `folder` = Ordner öffnen |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / an / aus | Breite der Vorschau in Pixeln / Beim Öffnen der Seite einlesen / Alle Steam-Konten dieses PCs zeigen |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / an / an | Export: `zip` = Eine ZIP-Datei, `folder` = Ein Ordner / Dateien nach Spiel und Datum benennen / Ein Ordner pro Spiel |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Bilder hinzufügen: `file` = Datum der Datei verwenden, `now` = Heutiges Datum verwenden / JPG-Qualität in Prozent / Längste Seite in Pixeln (0 = so groß, wie Steam erlaubt) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Ordner für Sicherungen / Sicherungen behalten (0 = alle) |
| `workshop_show` / `workshop_titles` | `all` / an | Workshop: `all` = Alle Beiträge, `outdated` = Nur mit wartendem Update, `problems` = Nur mit einem Problem, `orphan` = Nur nicht installierte Spiele / Namen und neueste Versionen bei Steam abfragen |
| `event_mode` | `remind` (`off`, `auto`) | Steam-Events – Was die App darf: `off` = Nichts, `remind` = Nur erinnern (ändert nichts bei Steam), `auto` = Liste selbst durchgehen und Gratis-Gegenstände abholen |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam-Events – Welche Liste: `new` = Neu für dich, `soon` = Demnächst, `releases` = Alle Neuerscheinungen |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | an / aus / an / an / an | Steam-Events – Entdeckungsliste durchgehen, wenn der Sale dafür etwas gibt / Auch ohne Sale (bringt nichts) / Gratis-Sticker des Tages abholen, falls der Sale einen hat / Meldung auf diesem PC / Meldung auf dem Handy |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam-Events – Stunden zwischen zwei Event-Prüfungen [1–48] / Nicht vor dieser Uhrzeit (Stunde, 0–23) [0–23] / Höchstens so viele Listen pro Tag [1–10] / Pause pro Spiel in Sekunden [1–60] / So viele Tage vorher ankündigen (0 = erst zum Start) [0–14] / So viele Tage vor dem Ende warnen (0 = nie) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam-Events – Melden bei: `sale` = Beginn eines großen Sales, `open` = Heute noch offene Gegenstände, `ending` = Ende eines Sales mit offenen Gegenständen, `awards` = Steam-Awards-Abstimmung, `nextfest` = Next Fest mit Gratis-Demos, `fest` = Themen-Festivals |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | an / an / an / an / an | Gratis-Spiele anderer Läden – Nach Gratis-Spielen anderer Läden schauen / Kurz nach dem Start eines angekündigten Spiels noch einmal schauen / Auch angekündigte Spiele zeigen / Meldung auf diesem PC / Meldung auf dem Handy |
| `gw_stores` | `epic, gog, prime` | Gratis-Spiele anderer Läden – Läden: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Gratis-Spiele anderer Läden – Melden bei: `new` = neuen Gratis-Spielen, `ending` = Angeboten, die bald enden, `next` = angekündigten Spielen |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Gratis-Spiele anderer Läden – Nachschauen alle (Stunden) [1–168] / "Endet bald" ab (Stunden vor dem Ende) [1–72] |
| `gw_prime_days` | 34 | Gratis-Spiele anderer Läden – Prime-Spiele in der Liste behalten (Tage) [7–120]. Amazon nennt nur den Tag, an dem ein Spiel beginnt, nie das Ende. Nach so vielen Tagen verschwindet es aus der Liste; zu haben ist es vielleicht trotzdem noch. |
| `gw_extras` / `gw_hide_done` | aus / aus | Gratis-Spiele anderer Läden – Auch Gratis-Zusätze (DLC) zeigen / Spiele ausblenden, die ich schon habe |
| `gw_country` | – | Gratis-Spiele anderer Läden – Store-Land. Zwei Buchstaben, bestimmt die Währung (DE = Euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | an / an / an / an | Erscheinungskalender – Erscheinungstermine der Wunschliste im Blick behalten / Kurz nach der geplanten Uhrzeit noch einmal nachschauen / Meldung auf diesem PC / Meldung auf dem Handy |
| `cal_tell` | `soon, out, moved, dated` | Erscheinungskalender – Melden bei: `soon` = Erscheint bald, `out` = Ist erschienen, `moved` = Termin wurde verschoben, `dated` = Termin wurde genannt |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Erscheinungskalender – So viele Tage vorher erinnern [1–60] / Zusätzliche Erinnerung, Tage vorher (0 = keine) [0–180] / Erinnerungen nicht vor (Uhr) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | an / an / an / an | Erscheinungskalender – Auch DLCs, Soundtracks und Software / Auch Early-Access-Starts / Auch Spiele, bei denen nur Monat, Quartal oder Jahr feststeht / Auch Spiele ganz ohne Termin |
| `cal_hours` / `cal_past_days` | 12 / 30 | Erscheinungskalender – Nachschauen alle (Stunden) [1–168] / Erschienene Spiele noch zeigen (Tage) [0–365] |
| `cal_view` | `month` | Erscheinungskalender – Der Kalender öffnet sich als: `month` = Monat, `list` = Liste |
| `cal_week` | `auto` | Erscheinungskalender – Die Woche beginnt am: `auto` = Wie im System, `monday` = Montag, `sunday` = Sonntag |
| `gn_on` | an | Neuigkeiten deiner Spiele – Neuigkeiten meiner Spiele sammeln (3.2.4) |
| `gn_games` | `all` | Neuigkeiten deiner Spiele – Nachschauen bei: `all` = allen Spielen der Bibliothek / `played` = Spielen, die ich gespielt habe / `recent` = Spielen der letzten zwei Wochen (3.2.4) |
| `gn_notify` | `star` | Neuigkeiten deiner Spiele – Melden bei Neuigkeiten von: `off` = keinem Spiel / `star` = Spielen mit Stern / `recent` = Spielen der letzten zwei Wochen und mit Stern / `played` = allen Spielen, die ich gespielt habe / `all` = allen Spielen (3.2.4) |
| `gn_tell` | `patch, news` | Neuigkeiten deiner Spiele – Melden bei: `patch` = Patchnotes / `news` = Neuigkeiten / `press` = Presse (3.2.4) |
| `gn_hours_recent` | 6 | Neuigkeiten deiner Spiele – Spiele mit Stern und der letzten zwei Wochen: alle (Stunden) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Neuigkeiten deiner Spiele – Andere gespielte Spiele: alle (Stunden) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Neuigkeiten deiner Spiele – Der ganze Rest: alle (Stunden) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Neuigkeiten deiner Spiele – Höchstens so viele Fragen an Steam pro Stunde [10–1200] (3.2.4) |
| `gn_pause` | 2 | Neuigkeiten deiner Spiele – Pause zwischen zwei Fragen (Sekunden) [1–60] (3.2.4) |
| `gn_each` | 5 | Neuigkeiten deiner Spiele – Neueste Beiträge je Spiel [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Neuigkeiten deiner Spiele – Beiträge verschwinden aus der Liste nach (Tagen) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Neuigkeiten deiner Spiele – Neuigkeiten für eine Meldung sammeln (Minuten, 0 = sofort) [0–1440] (3.2.4) |
| `gn_press` | aus | Neuigkeiten deiner Spiele – Auch Artikel der Presse (3.2.4) |
| `gn_guess` | an | Neuigkeiten deiner Spiele – Titel wie „Update 1.2“ zählen als Patchnotes, auch ohne Kennzeichen von Steam (3.2.4) |
| `gn_translate` | an | Neuigkeiten deiner Spiele – Den übersetzten Text zeigen, wo es einen gibt (3.2.4) |
| `gn_open_reads` | an | Neuigkeiten deiner Spiele – Öffnen markiert einen Beitrag als gelesen (3.2.4) |
| `gn_unread` | aus | Neuigkeiten deiner Spiele – Mit ungelesenen Beiträgen beginnen (3.2.4) |
| `gn_view` | `all` | Neuigkeiten deiner Spiele – Zuerst zeigen: `all` = Alles / `patch` = Patchnotes / `news` = Neuigkeiten / `press` = Presse (3.2.4) |
| `gn_desktop` | an | Neuigkeiten deiner Spiele – Meldung auf diesem PC (3.2.4) |
| `gn_phone` | an | Neuigkeiten deiner Spiele – Meldung auf dem Handy (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | an / an / an | Stolperdraht – Spielzeit überwachen (empfohlen) / Melden, wenn Steam keine Spielzeit dazuzählt / Melden, wenn App und Steam verschiedene Stunden zeigen |
| `tripwire_minutes` | 120 | Stolperdraht – Minuten ohne neue Spielzeit bis zur Meldung (30–1440, empfohlen 120) |
| `tripwire_diff_hours` | 3 | Stolperdraht – Erlaubter Unterschied in Stunden (0,5–100, empfohlen 3) |
| `tripwire_check_minutes` | 10 | Stolperdraht – Steam alle … Minuten fragen (5–120, empfohlen 10) |
| `tripwire_confirm` | 3 | Stolperdraht – Auffällige Prüfungen in Folge bis zur Meldung (1–20, empfohlen 3) |
| `tripwire_repeat_hours` | 24 | Stolperdraht – Nach … Stunden erneut an dasselbe Problem erinnern (0 = nie, empfohlen 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | an / an / an / an | Stolperdraht – Lernen, wie spät Steam sonst meldet, und bei Bedarf länger warten (empfohlen) / Auch melden, wenn wieder alles stimmt / Meldung auf diesem PC / Meldung auf dem Handy |
| `tripwire_restart` | an | Stolperdraht – Ein Spiel, das Steam nicht mehr zählt, beenden und neu starten (2.8.6) |
| `tripwire_catch_up` | an | Stolperdraht – Zeit nachholen, die bei Steam fehlt (2.8.6) |
| `tripwire_tries` | 2 | Stolperdraht – Versuche je Spiel, bevor die App aufgibt (2.8.6) |
| `tripwire_done_minutes` | 30 | Stolperdraht – Beendete Spiele: erlaubter Versatz in Minuten (2.8.6) |
| `tripwire_ignore` | leer | Stolperdraht – Diese Spiele nie prüfen (AppIDs, mit Komma getrennt) |
| `dice_state` | `any` | Was spiele ich heute? – Welche Spiele (2.8.0): `any` = alle, `new` = nie richtig gespielt, `started` = angefangen, `forgotten` = vergessen |
| `dice_players` | `any` | Was spiele ich heute? – Wer spielt: `any` = egal, `solo` = allein, `coop` = zusammen (Koop), `couch` = auf einem Sofa, `multi` = Mehrspieler |
| `dice_installed` / `dice_genres` | `any` / `[]` | Was spiele ich heute? – Installiert: `any`, `yes`, `no` / Genre |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Was spiele ich heute? – Durchgespielt in höchstens … Stunden [0–500] / Durchgespielt in mindestens … Stunden [0–500] / Mindestens … % positive Bewertungen [0–100]; 0 = egal |
| `dice_count` | 1 | Was spiele ich heute? – Spiele pro Wurf [1–6] |
| `dice_weight` | `equal` | Was spiele ich heute? – Fällt öfter: `equal` = alle gleich, `new` = wenig gespielt, `reviews` = gut bewertet, `short` = schnell durch, `forgotten` = lange nicht gespielt |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Was spiele ich heute? – „Nie richtig gespielt“ bis … Stunden [0–100] / „Vergessen“ nach … Tagen ohne Spielen [1–3650] / Die letzten … Vorschläge nicht wiederholen [0–500] |
| `dice_real` / `dice_free` / `dice_family` | an / an / an | Was spiele ich heute? – Nur echtes Spielen zählen: die Idle-Zeit dieser App abziehen / Auch kostenlose Spiele / Auch Spiele der Steam-Familie |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | aus / aus / aus / aus / aus / an | Was spiele ich heute? – Auch Programme / Auch Werkzeuge / Auch Demos / Auch Soundtracks und anderes Beiwerk / Auch Spiele, zu denen Angaben fehlen / Würfel rollen lassen |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Aufholrechner – Meine Stunden am Tag (3.0.8): `nonstop` = rund um die Uhr, `weeks` = wie in den letzten zwei Wochen, `own` = eigene Zahl [1–24] |
| `chase_lead` | 1 | Aufholrechner – So viele Stunden Vorsprung gelten als überholt |
| `chase_still` / `chase_same` / `chase_nonstop` | an / an / an | Aufholrechner – Diese Fälle zeigen: Wenn er aufhört / Wenn er so weitermacht / Wenn er 24/7 läuft |
| `chase_sort` | `hours` | Aufholrechner – Reihenfolge: `hours` = meiste Stunden zuerst, `soon` = am schnellsten überholt zuerst |
| `chase_refresh_hours` | 12 | Aufholrechner – Öffentliche Profile neu lesen nach … Stunden (0 = nur mit dem Knopf) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Aufholrechner – Spiel suchen (AppID) / Spieler |
| `dice_conds` / `dice_match` | `[]` / `all` | Was spiele ich heute? – Eigene Bedingungen / Ein Spiel passt, wenn es: `all` = alle Bedingungen erfüllt, `any` = mindestens eine Bedingung erfüllt |
| `dice_never` / `dice_last` | `[]` / `[]` | Was spiele ich heute? – Nie vorschlagen (AppIDs) / Die letzten … Vorschläge nicht wiederholen (AppIDs) |
| `awake_on` | an | PC-Schlaf – PC wach halten, solange etwas läuft (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | PC-Schlaf – Wach halten für: `playtime` = Spielzeit, `achievements` = Achievements, `free` = Free Packages, `cards` = Sammelkarten |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | aus / an / aus / aus | PC-Schlaf – Auch den Bildschirm anlassen / Auch wenn etwas nur wartet (eigenes Spiel, Zeitplan, Internet, Steam) / Auch wenn nur noch auf neue Spiele gewartet wird / Auch im Akkubetrieb |
| `awake_battery_min` | 30 | PC-Schlaf – Im Akkubetrieb nur bis (Prozent) [5–100] |
| `inv_on` | aus | Für Freunde unsichtbar – Beim Idlen vor Freunden verbergen (3.2.9) |
| `inv_status` | `invisible` | Für Freunde unsichtbar – Status beim Idlen: `invisible` = Unsichtbar, Chat geht weiter (empfohlen) / `offline` = Offline, ohne Chat (3.2.9) |
| `inv_after` | `before` | Für Freunde unsichtbar – Status danach: `before` = Wie vorher (empfohlen) / `online` = Online / `away` = Abwesend / `busy` = Beschäftigt / `nothing` = Verborgen bleiben (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Für Freunde unsichtbar – Verbergen bei: `playtime` = Spielzeit / `achievements` = Achievements / `cards` = Sammelkarten (3.2.9) |
| `inv_paused` | an | Für Freunde unsichtbar – Auch in Pausen verborgen bleiben (3.2.9) |
| `inv_own` | aus | Für Freunde unsichtbar – Zeigen, wenn ich selbst etwas spiele (3.2.9) |
| `inv_delay` | 60 | Für Freunde unsichtbar – Zurück nach dem letzten Spiel (Sekunden) [0–3600] (3.2.9) |
| `inv_respect` | an | Für Freunde unsichtbar – Status in Ruhe lassen, wenn ich ihn zwischendurch geändert habe (3.2.9) |
| `inv_strict` | aus | Für Freunde unsichtbar – Spiele erst starten, wenn ich verborgen bin (3.2.9) |
| `inv_window` | aus | Für Freunde unsichtbar – Nur zu bestimmten Uhrzeiten (3.2.9) |
| `inv_from` | 8 | Für Freunde unsichtbar – Von (Uhr) [0–23] (3.2.9) |
| `inv_to` | 18 | Für Freunde unsichtbar – Bis (Uhr) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Für Freunde unsichtbar – Meldung auf PC und Handy: `trouble` = Nur wenn etwas nicht klappt / `all` = Jedes Mal / `none` = Nie (3.2.9) |
| `after_action` | `none` | PC-Schlaf – Wenn alles fertig ist: `none` = Anbleiben, `sleep` = Energie sparen, `hibernate` = Ruhezustand, `shutdown` = Herunterfahren |
| `after_parts` | `playtime, achievements, free, cards` | PC-Schlaf – Das muss fertig sein |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | PC-Schlaf – Niemand an Maus und Tastatur seit (Minuten, 0 = nicht beachten) [0–240] / Countdown zum Abbrechen (Sekunden) [30–3600] / "Später" wartet (Minuten) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | aus / an / aus | PC-Schlaf – Das Ende der Zeitplan-Stunden zählt als fertig / Warten, solange ein anderes Programm den PC wach hält (Film, Download) / Jedes Mal (sonst nur einmal, danach bleibt er wieder an) |
| `after_window` / `after_from` / `after_to` | aus / 22 / 7 | PC-Schlaf – Nur zu bestimmten Uhrzeiten / Von (Uhr) / Bis (Uhr) |
| `after_desktop` / `after_phone` | an / an | PC-Schlaf – Meldung auf diesem PC / Meldung auf dem Handy |
| `cost_on` | an | Stromkosten – Stromkosten anzeigen (3.0.9) |
| `cost_watts` | 60 | Stromkosten – Verbrauch des PCs beim Idlen (Watt) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Stromkosten – Preis pro kWh [0–10000] / Währung (3.0.9) |
| `cost_anyway` | `never` | Stromkosten – Wäre der PC sowieso an?: `never` = Nein, er läuft nur fürs Idlen, `hours` = Ja, zu bestimmten Uhrzeiten, `always` = Ja, immer (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Stromkosten – Sowieso an ab (Uhr) / Sowieso an bis (Uhr) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Stromkosten – An diesen Tagen: `0` = Mo, `1` = Di, `2` = Mi, `3` = Do, `4` = Fr, `5` = Sa, `6` = So (3.0.9) |
| `cost_extra_watts` | 5 | Stromkosten – Mehrverbrauch durchs Idlen, wenn der PC sowieso an ist (Watt) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Stromkosten – Was mitzählt: `playtime` = Spielzeit, `achievements` = Achievements (3.0.9) |
| `cost_main` | `month` | Stromkosten – Große Zahl: `today` = Heute, `week` = Letzte 7 Tage, `month` = Dieser Monat, `year` = Dieses Jahr, `all` = Alles Erfasste (3.0.9) |
| `cost_night` | aus | Stromkosten – Zweiter Preis zu bestimmten Uhrzeiten (Nachtstrom) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Stromkosten – Zweiter Preis pro kWh [0–10000] / Zweiter Preis ab (Uhr) / Zweiter Preis bis (Uhr) (3.0.9) |
| `net_watch` | an | Internet-Ausfall – Erkennen, wenn das Internet weg ist (empfohlen) (2.5.1) |
| `net_check_minutes` | 1 | Internet-Ausfall – Alle … Minuten prüfen, ob das Internet da ist (1–60, empfohlen 1) (2.5.1) |
| `net_compare` | an | Internet-Ausfall – Danach mit Steam vergleichen (empfohlen) (2.5.1) |
| `net_compare_minutes` | 120 | Internet-Ausfall – So viele Minuten hat Steam Zeit zum Melden (30–720, empfohlen 120) (2.5.1) |
| `net_catch_up` | an | Internet-Ausfall – Fehlende Spielzeit und Achievements nachholen (empfohlen) (2.5.1) |
| `net_min_minutes` | 2 | Internet-Ausfall – Ausfälle erst ab so vielen Minuten melden (0–120, empfohlen 2) (2.5.1) |
| `net_note_back` | an | Internet-Ausfall – Melden, wenn das Internet wieder da ist (empfohlen) (2.5.1) |
| `net_note_result` | an | Internet-Ausfall – Ergebnis des Vergleichs melden (empfohlen) (2.5.1) |
| `net_board` | an | Internet-Ausfall – Ergebnis einmal als Info-Tafel in der Handy-App zeigen (empfohlen) (2.5.1) |
| `net_desktop` | an | Internet-Ausfall – Meldung auf diesem PC (2.5.1) |
| `net_phone` | an | Internet-Ausfall – Meldung auf dem Handy (2.5.1) |
| `net_keep` | an | Internet-Ausfall – Verlauf der Internet-Ausfälle speichern. Jeder Ausfall landet mit Beginn, Ende und Dauer in der Cache-Datenbank dieses PCs, dazu das Ergebnis des Vergleichs mit Steam. PC und Handy zeigen ihn unter „Internet und IP-Adressen“. (2.8.5) |
| `net_keep_days` | 365 | Internet-Ausfall – Ausfälle aufbewahren (Tage). 0 = für immer. Höchstens die neuesten 5.000 Ausfälle bleiben. (2.8.5) |
| `net_keep_short` | an | Internet-Ausfall – Auch kurze Ausfälle ohne Meldung aufschreiben (2.8.5) |
| `net_public_ip` | an | Internet-Ausfall – Adresse im Internet ermitteln. Fragt Cloudflare, von welcher Adresse dieser PC kommt, und zwar nur, wenn jemand die Übersicht am PC oder Handy ansieht. Sonst wird nichts gesendet. (2.8.5) |

## Bibliothek
| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | an | was zur Bibliothek zählt |
| `include_demos` | aus | Demos. Aus: Keine Demo bekommt Spielzeit, egal wie sie gestartet würde. Was eine Demo ist, sagt Steam selbst, nicht der Name. (4.0.6) |
| `include_unclear` | aus | Titel, die Steam nicht einordnet. Steam verrät nicht, ob das Demos sind. Solange das hier aus ist, bekommen sie keine Spielzeit. (4.0.6) |
| `extra_appids` | leer | von Hand ergänzte AppIDs |
| `excluded` | Anti-Cheat-Spiele | werden nie gestartet |
| `hidden_games` | `[]` | Ausgeblendete Spiele (AppIDs) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Ausblenden in: `library` = Spielzeit und Erfolge, `tools` = Statistik, Berichte und Werkzeuge, `files` = Spielstände, Screenshots und Workshop, `phone` = Handy-Apps, Sprache und KI (3.2.2) |
| `hide_running` | off | Ein ausgeblendetes Spiel anzeigen, solange es läuft (3.2.2) |
| `hide_alone` | off | Ausgeblendete Spiele nicht idlen und keine Erfolge freischalten (3.2.2) |
| `hide_sums` | on | Ausgeblendete Spiele in Summen und Fortschritt mitzählen (3.2.2) |
| `hide_note` | on | Unter der Liste zeigen, wie viele Spiele ausgeblendet sind (3.2.2) |
| `auto_refresh_minutes` | 3 | Bibliothek während des Laufs neu laden, 0 = aus |
| `watch_for_new_games` | an | Bereitschaft statt Ende |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | an / an / an | Spielbilder – Bilder in der Bibliotheksliste zeigen / Bilder neuerer Spiele bei Steam nachschlagen / Lücken aus SteamGridDB füllen (1.6.8) |
| `sgdb_key` | leer | SteamGridDB-Schlüssel. Kostenlos: dort mit Steam anmelden und den Schlüssel von der API-Seite kopieren. Er wird verschlüsselt gespeichert. |
| `pic_sgdb_style` | `any` | Stil der SteamGridDB-Bilder: `any` = Am besten bewertet, egal welcher Stil, `alternate` = Andere Grafik, `blurred` = Unscharfer Hintergrund, `white_logo` = Weißes Logo, `material` = Flach und schlicht, `no_logo` = Ohne Logo |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | aus / aus | Scherzbilder erlauben / Als „ab 18“ markierte Bilder erlauben |
| `pic_retry_days` | 14 | Fehlende Bilder erneut suchen nach (Tagen), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | an / an / 256 | Python: Nach dem Start alle gespeicherten Bilder in den Arbeitsspeicher holen (empfohlen) / Fehlende Bilder der ganzen Bibliothek nebenbei von Steam holen (empfohlen) / Arbeitsspeicher für Bilder (MB, 256 empfohlen), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | an | Bilder auch in der Store-Suche und bei Free Packages zeigen (1.7.4) |
| `spic_on` / `spic_paused` | aus / aus | Bilder des ganzen Steam-Stores / Von dir angehalten (1.7.4) |
| `spic_scope` | `store` | Welche Bilder: `store` = Ganzer Store (Bibliothek und Wunschliste zuerst), `library` = Nur meine Bibliothek, `wishlist` = Nur meine Wunschliste (1.7.4) |
| `spic_size` | `normal` | Bildgröße: `small` = Klein, 231 x 87 (je etwa 12 KB), `normal` = Normal, 460 x 215 (je etwa 42 KB, empfohlen), `large` = Groß, 920 x 430 (je etwa 95 KB) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | an / an / an / an / an / an | Bilder von Spielen / Bilder von DLCs / Bilder von Demos / Bilder von Software / Alles andere (Soundtracks, Videos, Mods, Hardware) / Auch noch nicht Erschienenes (1.7.4) |
| `spic_min_reviews` | 0 | Nur Spiele mit mindestens so vielen Bewertungen (0 = alle) (1.7.4) |
| `spic_folder` | "" | Wo diese Bilder liegen (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Höchstens so viel Platz für diese Bilder (GB, 0 = keine Grenze) / So viel bleibt auf dem Laufwerk immer frei (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Bilder gleichzeitig (6 empfohlen) / Höchstens Bilder pro Sekunde (20 empfohlen, schont Steams Server) / Tempolimit (Mbit/s, 0 = keins) (1.7.4) |
| `spic_when` | `always` | Wann geladen wird: `always` = Immer, im Hintergrund (empfohlen), `idle` = Nur wenn die App sonst nichts tut, `window` = Nur zu bestimmten Uhrzeiten (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Von (Stunde, 0–23) / Bis (Stunde, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | an / 90 | Pause, während ich selbst spiele (empfohlen) / Nach geänderten Bildern sehen nach (Tagen, 0 = nie) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | an / an / an / an / an | Steam-Familie (geliehene Spiele) (1.6.9) – Steam-Familie auslesen / Familie (geliehen) / Auch leihbare Spiele auflisten, die ich nie gespielt habe / Spalte „Besitzer“ in der Bibliothek zeigen / Auslesen, wer welches Spiel wann gespielt hat |
| `family_idle` / `family_achievements` | aus / aus | Geliehene Spiele idlen (Spielzeit) / Achievements in geliehenen Spielen freischalten |
| `family_quiet_days` | 14 | Spiel in Ruhe lassen, wenn andere es in den letzten … Tagen gespielt haben (0 = aus) [0–365] |
| `family_min_copies` | 1 | Nur Spiele, die die Familie mindestens … Mal besitzt [1–6] |
| `family_max_parallel` | 0 | Geliehene Spiele gleichzeitig (0 = keine eigene Grenze) [0–32] |
| `family_guard_own_days` | 0 | Auch eigene geteilte Spiele in Ruhe lassen, wenn andere sie in den letzten … Tagen gespielt haben (0 = aus) [0–365] |
| `family_skip_members` | leer | Nie Spiele dieser Personen idlen (Namen oder SteamID64, durch Kommas getrennt) |
| `family_refresh_hours` | 24 | Steam nach … Stunden neu fragen [1–720] |

## Spielzeit
| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `skip_above_hours` | 100 | Ziel-Spielzeit, 0 = kein Ziel |
| `hours_per_game` | 12 | Obergrenze pro Lauf, 0 = keine |
| `max_parallel` | 30 | gleichzeitig (1–32) |
| `slot_share` | aus | Freie Achievement-Plätze für Spielzeit nutzen |
| `slot_share_total` | 32 | Plätze für beide Modi zusammen (1–32) |
| `slot_share_pick` | `most_left` | Welches Spiel Platz macht: `most_left` = Am weitesten vom Ziel entfernt / `least_left` = Am nächsten am Ziel / `newest` = Zuletzt gestartet / `longest_run` = Läuft am längsten |
| `slot_share_same_game` | an | Läuft das wartende Spiel selbst gerade, nutzt es seinen eigenen Platz |
| `playlist_active` | `""` | Was läuft (2.0.8): `""` = Ganze Bibliothek / `@paid` = Nur bezahlte Spiele / `@free` = Nur kostenlose Spiele / `@free_first` = Erst kostenlose, dann bezahlte Spiele / `@paid_first` = Erst bezahlte, dann kostenlose Spiele / `@touch` = Jedes Spiel kurz anspielen (3.0.3) / `id` = Playlists |
| `playlists` | `[]` | Playlists: `name`, `games` (≤ 32), `goal` = `endless` (bis du stoppst) / `total` (bis jedes Spiel X h hat) / `each` (X h je Spiel, dann Schluss) / `app` (Ziel aus den Einstellungen), `hours`, `parallel` (Spiele gleichzeitig (0 = automatisch)), `order` = `list` (wie in dieser Liste) / `app` (wie über der Bibliothek gewählt), `excluded` (Auch Spiele von der Ausschlussliste laufen lassen) |
| `playlist_paid` | `goal: app` | Nur bezahlte Spiele: `goal`, `hours`, `parallel`, `unsold` (Auch Spiele, die Steam nicht mehr verkauft (Preis unbekannt)) |
| `playlist_split` | `goal: app` | Erst kostenlose, dann bezahlte Spiele / Erst bezahlte, dann kostenlose Spiele / Nur kostenlose Spiele: `goal`, `hours`, `parallel`, `fill` (Die untere Tabelle darf Plätze nutzen, die die obere frei lässt), `unknown` (Spiele ohne Preis), `family` (Aus der Familie geliehene Spiele) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Jedes Spiel kurz anspielen: Minuten je Spiel, 1–600 (3.0.3) |
| `touch_games` | `all` | Welche Spiele: `all` = Alle Spiele gemischt / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Minuten extra, 0–30. Steam zählt in ganzen Minuten und etwas verspätet. Mit etwas Reserve ist das Ziel sicher erreicht. (3.0.3) |
| `touch_parallel` | `0` | Jedes Spiel kurz anspielen: Spiele gleichzeitig (0 = automatisch), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Wenn du speicherst, während Spiele laufen: `all` = Alle Spiele stoppen, dann neu anfangen / `needed` = Nur Spiele neu starten, deren Zeit sich ändert. Gilt für die Einstellungen mit Speichern-Knopf. Die gelaufene Zeit zählt so oder so. (3.1.6) |
| `plan_active` | `""` | Welcher Plan läuft: `id` (3.1.7) |
| `plans` | `[]` | Ein Plan besteht aus Blöcken, die nacheinander laufen. Jeder Block sagt, welche Spiele, wie lange und in welcher Reihenfolge. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Welche Liste zuerst: `all` = Alle / `open` = Offen / `done` = Fertig / `skipped` = Übersprungen (3.0.3) |
| `list_start_when` | `switch` | Wann sie ausgewählt wird: `switch` = Bei jedem Wechsel in eine Ansicht / `start` = Nur beim Programmstart, danach merkt sich jede Ansicht ihre Liste (3.0.3) |
| `list_start_playtime` | `""` | Welche Liste zuerst – Spielzeit: `""` = Wie für alle Ansichten (3.0.3) |
| `list_start_achievements` | `""` | Welche Liste zuerst – Achievements: `""` = Wie für alle Ansichten / `checked` = Geprüft (3.0.3) |
| `list_start_free` | `""` | Welche Liste zuerst – Free Packages: `""` = Wie für alle Ansichten (3.0.3) |
| `slot_share_resume` | `first` | Pausierte Spiele laufen weiter: `first` = als Erstes, vor allen anderen / `queue` = in der normalen Reihenfolge |
| `slot_share_batch` | 1 | Platz machen, sobald so viele Spiele warten |
| `slot_share_wait_minutes` | 60 | … oder nach so vielen Minuten Wartezeit (0 = nie) |
| `slot_share_keep_minutes` | 5 | Spiele nicht pausieren, die fertig sind in (Minuten) |
| `slot_share_min_run_minutes` | 0 | Jedes Spiel mindestens laufen lassen (Minuten) |
| `slot_share_return_seconds` | 30 | Platz zurückgeben nach (Sekunden) |
| `slot_share_slow_minutes` | 30 | Freischalten gilt als langsam ab (Minuten pro Spiel) |
| `slot_share_slow_max` | 0 | Langsame Freischaltungen gleichzeitig (0 = keine eigene Grenze) |
| `playtime_order` | `least_left` | Reihenfolge |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0,00 / 0 / `DE` / leer | Ziel Preis pro Stunde |
| `paid_on` | aus | Bezahlte Preise – Kaufhistorie von selbst einlesen (3.3.0) |
| `paid_days` | 1 | Bezahlte Preise – Neu einlesen nach Tagen [1–30] (3.3.0) |
| `paid_else` | `regular` | Bezahlte Preise – Spiele ohne bekannten Kauf: `regular` = Normalen Steam-Preis nehmen / `current` = Heutigen Steam-Preis nehmen / `none` = Weglassen (3.3.0) |
| `paid_split` | `price` | Bezahlte Preise – Mehrere Spiele in einem Einkauf: `price` = Nach den normalen Preisen aufteilen / `even` = Gleichmäßig aufteilen (3.3.0) |
| `paid_dlc` | aus | Bezahlte Preise – DLCs und Soundtracks zum Preis des Spiels zählen (3.3.0) |
| `paid_gifts` | an | Bezahlte Preise – Geschenke für andere als Ausgabe zählen (3.3.0) |
| `paid_ingame` | an | Bezahlte Preise – Käufe in Spielen als Ausgabe zählen (3.3.0) |
| `paid_guard` | an | Bezahlte Preise – Rückgabe-Schutz zählt ab dem echten Kauftag (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Bezahlte Preise – Melden bei: `deadline` = Die Rückgabefrist läuft bald ab / `cheaper` = Ein Spiel, das ich noch zurückgeben kann, wurde billiger (3.3.0) |
| `paid_tell_days` | 2 | Bezahlte Preise – Tage vor Fristende melden [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Bezahlte Preise – Melden ab so viel Prozent billiger [1–90] (3.3.0) |
| `paid_desktop` | an | Bezahlte Preise – Meldung auf diesem PC (3.3.0) |
| `paid_phone` | an | Bezahlte Preise – Meldung auf dem Handy (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | Durchspielzeit als Ziel (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | Zugang zu IGDB, Spalte in der Bibliothek, Tage bis zur nächsten IGDB-Anfrage (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | an / 14 / 2,0 | Rückerstattungs-Schutz |
| `licence_check` / `licence_retry_days` | an / 7 | Spiele ohne Lizenz auslassen / Bei Steam erneut nachfragen nach (Tage) [1–365] (1.7.5) |
| `dlc_check` | an | Achievements von DLCs auslassen, die nicht auf dem Konto sind (2.4.5) |
| `dlc_archived` | an | Auch archivierte Achievements auslassen (2.4.5) |
| `dlc_button` | an | „Fehlende DLCs“ über der Liste zeigen (2.4.5) |
| `dlc_prices` | an | Nachsehen, was die fehlenden DLCs kosten (2.4.5) |
| `dlc_retry_days` | 7 | Solche Spiele erneut prüfen nach (Tagen) (2.4.5) |
| `dlc_click_minutes` | 10 | Erneut prüfen, nachdem ein DLC in Steam geöffnet wurde (Minuten) (2.4.5) |
| `dlc_price_hours` | 24 | Preise fehlender DLCs behalten (Stunden) (2.4.5) |
| `achs_on` | an | Seite „Sets“ im Achievements-Fenster (2.5.9) |
| `achs_run` | an | Der Automatiklauf hält sich an die Ziele (2.5.9) |
| `achs_goal` | 100 | Ziel je Set (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Ziel je DLC-Set (%) (2.5.9) |
| `achs_pick` | common | Welche unter 100 % zuerst drankommen: `common` = Häufigste zuerst (empfohlen), `rare` = Seltenste zuerst, `order` = In der Reihenfolge des Spiels, `random` = Zufällig (2.5.9) |
| `achs_sort` | steam | Reihenfolge der Sets: `steam` = Wie bei Steam, `name` = Nach Name, `least` = Wenigster Fortschritt zuerst, `most` = Meister Fortschritt zuerst, `size` = Größtes Set zuerst (2.5.9) |
| `achs_show` | all | Zuerst gezeigte Sets: `all` = Alle Sets, `open` = Noch offen, `done` = Am Ziel, `closed` = Unerreichbar (2.5.9) |
| `achs_single` | an | Auch bei Spielen mit nur einem Set (2.5.9) |
| `achs_column` | an | Spalte „Set“ in der Achievements-Liste (2.5.9) |
| `achs_english` | aus | Namen der Sets auf Englisch (2.5.9) |
| `pause_when_playing` / `pause_ignore` | an / leer | Pause beim Selberspielen |
| `limit_watch` | an | Melden, wenn ich selbst ein Spiel starte und alle Steam-Plätze belegt sind (1.9.9) |
| `limit_watch_action` | `room` | Was dann passiert: `tell` = Nur melden / `room` = Melden, und ein Idle-Spiel macht Platz |
| `limit_watch_pick` | `most_left` | Welches Spiel Platz macht: `most_left` = Am weitesten vom Ziel entfernt / `least_left` = Am nächsten am Ziel / `newest` = Zuletzt gestartet / `longest_run` = Läuft am längsten |
| `limit_watch_total` | 32 | Gilt als voll ab mehr als so vielen Spielen (1–32) |
| `limit_watch_seconds` | 5 | Nachsehen alle (Sekunden) |
| `limit_watch_after_seconds` | 0 | Erst, wenn mein Spiel so lange läuft (Sekunden) |
| `limit_watch_repeat_minutes` | 0 | Erneut erinnern alle (Minuten, 0 = einmal pro Spiel) |
| `limit_watch_desktop` | an | Benachrichtigung an diesem PC |
| `limit_watch_phone` | an | Meldung in der Handy-App |
| `limit_watch_room_default` | an | Die einmalige Umstellung auf `room` (2.1.7) ist erledigt |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | an / `pause` (`notify`) / `playtime, achievements, cards` | Spielen auf einem anderen Gerät |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Sekunden zwischen zwei Prüfungen / Wartezeit nach Spielende in Minuten / Nach so vielen Minuten ohne Antwort weiterlaufen (0 = weiter warten) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | an / an / aus / leer | Meine angemeldeten Steam-Geräte fragen (Steam-Login) / Steam-Profil fragen (Web-API-Key) / Auch Nicht-Steam-Spiele zählen (nur Geräteliste) / Geräte, die nicht zählen |
| `rank_card` | an | Ranglisten-Jäger auf der Statistikseite zeigen (1.9.5) |
| `rank_cards_first` | an | Zahlenkarten über dem Ranglisten-Jäger zeigen (3.0.1) |
| `rank_view` | `all` | Countdown und Etappen für: `all` = Gesamt / `paid` = Nur bezahlte Spiele / `known` = Zählt für Steam (2.4.9) |
| `rank_table` | an | Tabelle „Gesamt / nur bezahlte Spiele“ zeigen (2.4.9) |
| `rank_goal_mode` | `list` | Etappen: `list` = aus einer Liste / `step` = alle paar Stunden eine |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Liste der Etappen. Mit Strichpunkt getrennt, 50k geht auch. Mit Namen wird es ein Rivale: Freund = 40k. Rivalen zählen in beiden Arten. |
| `rank_step_hours` | 2000 | Eine Etappe alle … Stunden |
| `rank_step_rows` | 5 | So viele davon zeigen |
| `rank_far_goal` | 100000 | Zweites Ziel daneben, in Stunden (0–100000000). Ein fernes Ziel mit eigenem Countdown, neben dem der nächsten Etappe. 0 schaltet es aus; ist es erreicht, verschwindet es. |
| `rank_stripes` | `rows` | Liste der Plätze und Etappen abwechselnd einfärben: `rows` = jede zweite Zeile / `columns` = jede zweite Spalte / `both` = Zeilen und Spalten / `off` = gar nicht (3.0.1) |
| `rank_clock` | `seconds` | Countdown: `seconds` = auf die Sekunde / `minutes` = auf die Minute / `days` = in Tagen |
| `rank_titles` | an | Meinen Rang-Titel zeigen |
| `rank_decimals` | 3 | Nachkommastellen der Gesamtspielzeit (0–20). Für die große Zahl auf der Statistikseite und in der Handy-App; kleine Kacheln bleiben kurz. Steam selbst zählt nur Minuten, alles Feinere zählt das Programm live hoch. Seine Uhr endet bei Nanosekunden: ps, fs und as darunter sind reine Show. |
| `rank_split` | an | Ab 4 Stellen in Stunden, Minuten, Sekunden, Millisekunden usw. aufteilen |
| `rank_live_rate` | 10 | Aktualisierungen pro Sekunde, wenn aufgeteilt (1–30) |
| `rank_days` | `total` | Gesamtspielzeit darunter in Tage umrechnen: `total` = Tage mit Nachkommastelle (730,4 Tage) / `split` = Tage, Stunden, Minuten und Sekunden / `off` = Aus |
| `rank_pace` | `auto` | Tempo: `auto` = automatisch / `measured` = von der App gemessen / `two_weeks` = Steams letzte zwei Wochen / `plan` = Bestfall (alle Plätze rund um die Uhr) |
| `rank_window_days` | 7 | Über die letzten … Tage messen |
| `rank_min_hours` | 12 | Der Messung nach … Stunden vertrauen |
| `rank_history_days` | 0 | Gemessenen Verlauf … Tage behalten. 0 = für immer. Der Verlauf ist eine Zahl pro Stunde, später eine pro Tag. |
| `rank_count_free` | an | Kostenlose Spiele mitzählen |
| `rank_count_apps` | an | Programme mitzählen |
| `rank_count_tools` | an | Werkzeuge mitzählen (4.0.6) |
| `rank_count_family` | aus | Geliehene Familienspiele mitzählen |
| `rank_paid_unsold` | aus | Nicht mehr verkaufte Spiele als bezahlt zählen (2.4.9) |
| `rank_ladder` | aus | Steam Ladder nach meinem Platz fragen. Schickt deine Steam-ID und deinen Schlüssel an steamladder.com, sonst nichts. Alles oben funktioniert auch ohne. (2.1.2) |
| `ladder_key` | `""` | Steam-Ladder-Schlüssel. Kommt aus deinem Konto auf steamladder.com. Er wird verschlüsselt gespeichert. |
| `rank_ladder_area` | `country` | Rivalen zeigen aus: `country` = meinem Land / `region` = meiner Region (Kontinent) (3.0.0) / `world` = der ganzen Welt |
| `rank_ladder_minutes` | 10 | Zahlen von Steam Ladder neu laden alle … Minuten. 0 = nur mit dem Knopf. (3.0.0) |
| `rank_ladder_rows` | 5 | So viele Rivalen zeigen |
| `rank_ladder_patron` | aus | Ich bin Steam-Ladder-Patreon. Steam Ladder aktualisiert dein Profil dann jede Stunde von selbst. Die App stößt das nicht mehr an, sie lädt nur noch die Zahlen. (4.0.7) |
| `rank_ladder_refresh` | an | Steam Ladder mein Profil vor dem Fragen neu einlesen lassen. Sonst kann dein Platz auf alten Stunden beruhen. Höchstens alle 4 Stunden. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Meine Stunden neu einlesen lassen alle … Stunden. Zu festen Uhrzeiten, gezählt ab Mitternacht. 4 = um 0, 4, 8, 12, 16 und 20 Uhr. Lehnt Steam Ladder ab, versucht die App es jede Minute erneut. (3.0.0) |
| `rank_places` | an | Die nächsten Plätze zeigen, auch weit unter den Top 100 (2.9.2) |
| `rank_place_rows` | 5 | So viele nächste Plätze zeigen (2.9.2) |
| `rank_place_step` | 0 | Schritte zwischen den Plätzen. 1 = jeder einzelne Platz. 0 = automatisch: runde Zahlen, die zu deinem Platz passen. (2.9.2) |
| `rank_place_since` | `day` | Meinen Platz vergleichen mit: `day` = dem Vortag, `week` = der Vorwoche, `month` = dem Vormonat, `start` = dem allerersten Blick (2.9.2) |
| `party_on` | an | Feiern, wenn die Gesamtspielzeit ein Ziel erreicht (3.0.7) |
| `party_goals` | `20000` | Ziele zum Feiern. Mit ; trennen, auf Wunsch mit Namen: 20k; Halbzeit = 50000 (3.0.7) |
| `party_source` | `own` | Gefeiert werden: `own` = nur diese Ziele / `countdown` = die Etappen des Countdowns / `both` = beide (3.0.7) |
| `party_view` | `all` | Diese Gesamtspielzeit zählt: `all` = Gesamt / `paid` = Nur bezahlte Spiele / `known` = Zählt für Steam (3.0.7) |
| `party_late_days` | 7 | Eine Feier bis zu … Tage später nachholen. Für Ziele, die erreicht wurden, bevor die App sie feiern konnte. 0 = nie. (3.0.7) |
| `party_show` | `note` | Am PC: `note` = ein kleiner Hinweis mit Knopf / `open` = gleich das Bild, wenn das Fenster vorne ist / `off` = nichts, nur eine Zeile in der Statistik (3.0.7) |
| `party_animate` | an | Ein bisschen Konfetti fallen lassen (3.0.7) |
| `party_wait_play` | an | Warten, solange ich selbst spiele (3.0.7) |
| `party_quiet` | an | Während der Ruhezeit warten (3.0.7) |
| `party_quiet_from` | 22 | Ruhe ab (Uhr) (3.0.7) |
| `party_quiet_to` | 8 | Ruhe bis (Uhr) (3.0.7) |
| `party_phone` | an | Auch der Handy-App Bescheid geben (3.0.7) |
| `party_humor` | an | Ein trockener Satz unter der Zahl (3.0.7) |
| `party_pic_form` | `wide` | Format: `wide` = breit (1920 × 1080) / `square` = quadratisch (1080 × 1080) / `story` = hochkant (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Farben: `auto` = wie das Fenster / `dark` = dunkel / `light` = hell (3.0.7) |
| `party_pic_name` | – | Name auf dem Bild. Leer lassen für ein Bild ohne Namen. (3.0.7) |
| `party_pic_date` | an | Datum auf dem Bild (3.0.7) |
| `party_pic_days` | an | Tage am Stück auf dem Bild (3.0.7) |
| `party_pic_games` | an | Anzahl der Spiele auf dem Bild (3.0.7) |

## Achievements
| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `achievements_max_parallel` | 1 | gleichzeitig |
| `achievements_max` | 0 | maximal pro Spiel, 0 = alle |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | Pause zwischen Achievements |
| `achievements_natural` | aus | häufige zuerst |
| `ach_pace_mode` | `manual` | Reihenfolge und Pausen: `manual` = Manuell (eigene Pause in Sekunden) / `global` = Aus den weltweiten Freischalt-Quoten / `friend` = Wie im öffentlichen Profil eines Freundes |
| `ach_pace_basis` | `game` | Zeit angeben als `game` = Stunden pro Spiel / `achievement` = Durchschnittsminuten pro Achievement |
| `ach_pace_hours` | 10 | Stunden für alle Achievements eines Spiels |
| `ach_pace_minutes` | 15 | Minuten pro Achievement (Durchschnitt) |
| `ach_pace_even_share` | 25 | Anteil der Zeit, der gleichmäßig verteilt wird (%) |
| `ach_pace_jitter` | 30 | Zufällige Abweichung jeder Pause (± %) |
| `ach_pace_min_gap_seconds` | 20 | Kürzeste Pause (Sekunden) |
| `ach_pace_max_gap_minutes` | 180 | Längste Pause (Minuten, 0 = ohne Grenze) |
| `ach_pace_first_delay_minutes` | 5 | Wartezeit vor dem ersten Achievement (Minuten) |
| `ach_pace_friend` | – | Freund (SteamID64, Profil-Link oder eigener Name) |
| `ach_pace_friend_speed` | 1 | Tempo (2 = doppelt so schnell wie der Freund) |
| `ach_pace_missing` | `global` | Achievements, die dem Freund fehlen: `global` = danach nach weltweiter Quote freischalten / `blend` = dazwischen freischalten, wo die weltweite Quote passt / `skip` = gesperrt lassen |
| `ach_pace_fallback` | `global` | Wenn das Profil zu einem Spiel nichts zeigt: `global` = die weltweiten Quoten nehmen / `skip` = das Spiel in Ruhe lassen |
| `ach_pace_more` | – | Weitere Profile (mit Komma getrennt) (2.5.4) |
| `ach_pace_pick` | `first` | Bei mehreren Profilen: `first` = das erste nehmen, das passt / `most` = das mit den meisten Achievements nehmen (2.5.4) |
| `ach_pace_take` | `both` | Aus dem Profil übernehmen: `both` = Reihenfolge und Pausen / `order` = nur die Reihenfolge (2.5.4) |
| `ach_pace_stretch` | `speed` | Länge eines Spiels: `speed` = wie im Profil, geändert durch das Tempo / `total` = auf die unten eingestellte Zeit strecken oder stauchen (2.5.4) |
| `ach_pace_min_cover` | 20 | So viele Achievements mit Uhrzeit muss das Profil haben (%, 0 = egal) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Profil übergehen, wenn mehr auf einmal kamen (%, 100 = nie) (2.5.4) |
| `ach_pace_keep_days` | 30 | Vorlagen behalten (Tage, 0 = Steam jedes Mal fragen) (2.5.4) |
| `ach_pace_night` | aus | Nachts nichts freischalten (2.5.4) |
| `ach_pace_night_from` | 23 | Ruhe ab (Uhr) (2.5.4) |
| `ach_pace_night_to` | 7 | Ruhe bis (Uhr) (2.5.4) |
| `ach_pace_night_spread` | 45 | Nach der Nacht zufällig bis zu … Minuten später weitermachen (2.5.4) |
| `ach_pace_games` | – | Eigenes Profil für dieses Spiel (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Schnellste 100 %: Reihenfolge (`effort`, `rarest`, `open`, `progress`, `hours`), höchstens offene Achievements, kleinste Quote, kleinster Fortschritt, welche Spiele fehlen sollen, Gewicht der seltenen |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Wie lange weltweite Quoten frisch bleiben, gleichzeitig gelesene Spiele, Pause zwischen zwei Anfragen |
| `ach_guide_*` | `steam` | Anleitungssuche: Seite (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), eigene Adresse, zusätzliche Wörter, genaue Wortfolge, Reihenfolge bei Steam |
| `ach_chart_*` | 90, `day`, `auto` | Diagramm: Zeitraum in Tagen (0 = alles), Balken pro `day`/`week`/`month`/`year`, Quelle, logarithmische Skala, laufende Summe |
| `ach_count_library` | an | jedes Achievement der Bibliothek zählen |
| `ach_count_steam` | an | zählen wie das Steam-Profil (1.0.9) |
| `ach_table_on` | an | Tabelle „Bibliothek, Free Packages, ganz Steam“ im Achievements-Reiter zeigen (2.2.1) |
| `ach_table_games` | an | Spalte mit der Anzahl der Spiele (2.2.1) |
| `ach_table_have` | an | Spalte mit dem, was du schon hast (2.2.1) |
| `ach_table_gone` | aus | Auch Spiele zählen, die es nicht mehr zu kaufen gibt (2.2.1) |
| `ach_table_only_games` | aus | „Alle Spiele auf Steam“: nur echte Spiele, keine Demos und keine Software (2.2.1) |
| `perfect_on` | `true` | Spiele mit 100 % im Blick behalten (3.2.0) |
| `perfect_hours` | `12` | Nachschauen alle (Stunden) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Melden bei: `new` Neue Achievements kamen dazu / `gone` Achievements wurden zurückgesetzt / `back` Ein Spiel hat wieder 100 % (3.2.0) |
| `perfect_min` | `1` | Erst ab so vielen neuen Achievements melden (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Wann der Erfolge-Modus die neuen freischaltet: `run` Sobald er das nächste Mal läuft / `wait` Erst nach einigen Tagen / `hand` Nur wenn ich es sage (3.2.0) |
| `perfect_wait_days` | `7` | So viele Tage warten (1–90) (3.2.0) |
| `perfect_family` | `false` | Auch geliehene Spiele aus der Steam-Familie (3.2.0) |
| `perfect_keep_days` | `365` | Spiele mit wieder 100 % in der Liste behalten (Tage) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Meldung auf diesem PC (3.2.0) |
| `perfect_phone` | `true` | Meldung auf dem Handy (3.2.0) |
| `catalog_cache` | aus | Antworten für jede App auf Steam cachen, nicht nur für deine Bibliothek (1.1.9) |
| `cache_dir` | leer | eigener Ordner für alle Caches; leer = `<Datenordner>\cache` (1.1.9) |
| `log_dir` | leer | eigener Ordner für die Protokolldateien; leer = Datenordner (1.8.3) |
| `move_compare` | `content` | wie eine verschobene Kopie verglichen wird: `content` (Inhalt) oder `size` (Größe) (1.8.3) |
| `move_originals` | `delete` | Originale nach dem Verschieben: `delete` (löschen) oder `keep` (behalten) (1.8.3) |
| `connect_settings` | `old` | wessen Einstellungen beim Verbinden eines alten Ordners zählen: `old` (die des Ordners) oder `new` (die dieses PCs) (2.1.5) |
| `achievements_order` | `progress` | Reihenfolge |

## Free Packages
| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | an/aus/an/an/aus/aus | Arten |
| `free_only_achievements` / `free_only_trading_cards` | an / aus | Merkmale |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | an | Prüfungen vor dem Holen |
| `free_only_wishlist` / `free_only_promos` | aus | eingrenzen |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | an / an / an / aus | 🔄 Neu-laden-Abfrage: was gelöscht wird (letzte Auswahl wird gemerkt) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steams Aktivierungsgrenze |
| `free_random_checks` | 2 | zufällige Pakete, die nach einer Ablehnung entscheiden, 0 = bis eins klappt |
| `free_request_delay` | 1,5 | Sekunden zwischen Anfragen |
| `free_include_playtests` / `free_playtest_request` | aus / aus | Playtests als eigene Art; Zugang zu geschlossenen anfragen |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / aus / an | Mindestbewertung in %, Mindestanzahl an Bewertungen, Titel ohne Bewertungen behalten, Bewertung des Basisspiels nutzen |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | Steam-Tag-IDs gewünscht / unerwünscht; `any` (einer) oder `all` (alle) |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / aus / an | Steam-Sprachnummern; `any` oder `all`, nur mit voller Sprachausgabe, Titel ohne Angaben behalten |
| `free_pause_when_playing` / `free_pause_resume_minutes` | an / 0 | Einlösen pausieren, während du spielst; Extraminuten nach dem Schließen |
| `free_watch_hours` / `free_watch_claim` | 0 / an | Wächter |
| `free_live` / `free_live_minutes` | an / 5 | Steams Änderungsliste mitlesen; Minuten zwischen zwei Blicken (1–1440) |
| `free_live_first` / `free_live_tell` | all / all | was nach vorn kommt / was gemeldet wird: `all`, `timed` (nur mit Enddatum), `off` |
| `free_live_claim` | aus | Funde sofort hinzufügen, auch wenn Free Packages gerade nicht läuft |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | an / 6 / 30 | noch nicht erschienene Pakete merken; alle … Stunden erneut ansehen; Fund nach … Tagen vergessen |
| `free_live_catalog` | an | geänderte Spiele in den Steam-Katalog schreiben (braucht `catalog_cache`) |
| `free_dlc` | an | Bei jedem Spiel nach Gratis-DLCs schauen (2.4.6) |
| `free_dlc_own` | an | Auch Spiele, die du schon hast (2.4.6) |
| `free_dlc_first` | new | Ganz nach vorn in der Liste: `new` = DLCs gerade geholter Spiele, `all` = Alle Gratis-DLCs, `off` = Keine, Reihenfolge der Liste behalten (2.4.6) |
| `free_dlc_claim` | new | Ohne „Start“ hinzufügen: `new` = Direkt nachdem ihr Spiel dazukam, `all` = Alle, `off` = Nie, nur wenn Free Packages läuft (2.4.6) |
| `free_dlc_always` | an | Auch wenn DLCs oben abgewählt sind (2.4.6) |
| `free_dlc_steam` | aus | DLCs in Steam öffnen, die nur Steam selbst hinzufügen kann (2.4.6) |
| `free_dlc_tell` | an | Melden, wenn welche gefunden wurden (2.4.6) |
| `free_dlc_days` | 14 | Ein Spiel erneut prüfen nach (Tagen) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Pause zwischen zwei Anfragen (ms) (2.4.6) |
| `pipeline_loop` | an | Dauerlauf-Schleife: nach dem Cooldown die nächsten Pakete (die übrigen Pipeline-Schritte wurden in 1.0.5 entfernt) |

## Werkzeuge
| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | Sammelkarten |
| `cards_order` | fewest_drops | Reihenfolge: `fewest_drops` wenigste Drops zuerst, `most_drops` meiste Drops zuerst, `least_played` am wenigsten gespielt zuerst, `most_played` am meisten gespielt zuerst, `name` nach Name, `appid` nach AppID, `random` zufällig (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Aufwärmen: Spiele unter so vielen Stunden zuerst gemeinsam laufen lassen (0 = aus) / Spiele gleichzeitig beim Aufwärmen (1.6.1) |
| `cards_mode` | `sweep` | Sammelkarten – Wie: `sweep` = In einem Rutsch (empfohlen) / `all` = Alle gleichzeitig / `own` = Eigene Zahlen (3.0.4) |
| `cards_sweep_hours` | 3.0 | Sammelkarten – Stunden, die ein Spiel vorher braucht (3.0.4) |
| `cards_quick_minutes` | 5 | Sammelkarten – Nach neuen Karten sehen alle (Minuten) (3.0.4) |
| `cards_skip_hours` | 6.0 | Sammelkarten – Stunden ohne Karte, bis andere vorgehen (3.0.4) |
| `cards_hold_others` | an | Sammelkarten – Spielzeit und Achievements so lange pausieren (3.0.4) |
| `cards_tell` | `card` | Sammelkarten – Meldung ans Handy: `card` = bei jeder Karte / `game` = bei jedem fertigen Spiel / `end` = nur wenn alles fertig ist / `off` = nie (3.0.4) |
| `cw_on` | aus | Kartenwächter – Von selbst nach offenen Sammelkarten schauen (3.3.1) |
| `cw_hours` | 12 | Kartenwächter – Nachschauen alle (Stunden) [1–168] (3.3.1) |
| `cw_do` | `start` | Kartenwächter – Wenn Karten offen sind: `start` = Holen / `tell` = Nur Bescheid sagen (3.3.1) |
| `cw_which` | `all` | Kartenwächter – Welche Karten zählen: `all` = Alle offenen Karten / `new` = Nur seit dem letzten Blick dazugekommene (3.3.1) |
| `cw_only` | aus | Kartenwächter – Nur die Spiele mit neuen Karten abarbeiten (3.3.1) |
| `cw_min` | 1 | Kartenwächter – Erst ab so vielen offenen Karten starten [1–100] (3.3.1) |
| `cw_busy` | `now` | Kartenwächter – Wenn gerade Spielzeit oder Achievements laufen: `now` = Karten trotzdem starten / `wait` = Warten, bis sie fertig sind (3.3.1) |
| `cw_refund` | an | Kartenwächter – Spiele in Ruhe lassen, die man noch zurückgeben kann (3.3.1) |
| `cw_desktop` | an | Kartenwächter – Meldung auf diesem PC (3.3.1) |
| `cw_phone` | an | Kartenwächter – Meldung auf dem Handy (3.3.1) |
| `market_sell_enabled` | off | Verkaufen erlauben (immer mit Vorschau und Rückfrage) (1.6.1) |
| `market_strategy` | lowest | Preisregel: `lowest` wie das günstigste Angebot, `undercut` knapp unter dem günstigsten Angebot, `median` Median der letzten Verkäufe, `higher` der höhere Wert aus Angebot und Median (1.6.1) |
| `market_undercut` | 1 | Unterbieten um (Cent) (1.6.1) |
| `market_adjust_percent` | 0 | Preis anheben oder senken (%) (1.6.1) |
| `market_min_price` | 0.05 | Niedrigster Preis, den der Käufer zahlt (1.6.1) |
| `market_review_above` | 2 | Über diesem Preis nur einzeln (0 = aus) (1.6.1) |
| `market_keep_copies` | 1 | Exemplare jedes Gegenstands, die bleiben (1.6.1) |
| `market_keep_foil` | on | Glanzkarten nie verkaufen (1.6.1) |
| `market_kinds` | card | „Vorschlagen“ wählt: `card` Karte, `foil` Glanzkarte, `booster` Booster-Pack, `background` Hintergrund, `emoticon` Emoticon, `gems` Edelsteine, `other` Sonstiges (1.6.1) |
| `market_exclude` | "" | Gegenstände dieser Spiele nie verkaufen (AppIDs) (1.6.1) |
| `market_daily_items` | 50 | Höchstens Stück pro Tag (0 = ohne Grenze) (1.6.1) |
| `market_daily_value` | 0 | Höchstens Betrag pro Tag (0 = ohne Grenze) (1.6.1) |
| `market_price_pause` | 4 | Pause zwischen Preisen (Sekunden) (1.6.1) |
| `market_sell_pause` | 10 | Pause zwischen Verkäufen (Sekunden) (1.6.1) |
| `market_sell_block` | 0 | Längere Pause nach so vielen Teilen (0 = nie) (3.2.5) |
| `market_sell_rest` | 5 | Dauer dieser Pause (Minuten) (3.2.5) |
| `market_sell_waiting` | 0 | Warten, solange so viele Angebote unbestätigt sind (0 = nicht prüfen) (3.2.5) |
| `market_sell_order` | `list` | Reihenfolge beim Verkaufen: `list` = wie in der Liste, `dear` = Teuerstes zuerst, `cheap` = Billigstes zuerst, `game` = Spiel für Spiel (3.2.5) |
| `market_backoff_minutes` | 5 | Wartezeit nach „zu viele Anfragen“ (Minuten) (1.6.1) |
| `market_price_hours` | 12 | Einen Preis verwenden für (Stunden) (1.6.1) |
| `market_currency` | 3 | Währung, solange das Guthabenkonto unbekannt ist (1.6.1) |
| `market_destroy_enabled` | off | Edelsteine, Abzeichen und Booster erlauben (nicht umkehrbar) (1.6.1) |
| `market_orders_with_prices` | off | „Preise holen“ fragt auch das höchste Kaufgebot ab (1.8.9) |
| `market_order_min_percent` | 70 | An ein Kaufgebot nur ab diesem Anteil des günstigsten Angebots verkaufen (%, 0 = immer) (1.8.9) |
| `market_order_levels` | 1 | So viele Preisstufen der Kaufgebote nutzen (1.8.9) |
| `market_reprice_raise` | on | Neue Preise dürfen auch höher sein (1.8.9) |
| `market_reprice_max_drop` | 50 | Einen Preis nie um mehr senken als (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Kleinere Preisänderungen auslassen (Cent) (1.8.9) |
| `market_reprice_min_days` | 0 | Nur Angebote, die mindestens so viele Tage alt sind (1.8.9) |
| `market_booster_keep` | 0 | Booster-Packs je Spiel, die geschlossen bleiben (1.8.9) |
| `market_booster_gems_keep` | 0 | Edelsteine, die übrig bleiben sollen (1.8.9) |
| `market_booster_untradable` | off | Auch Edelsteine nutzen, die ein nicht handelbares Pack ergeben (1.8.9) |
| `market_booster_max` | 10 | Höchstens so viele Booster-Packs auf einmal herstellen (0 = keine Grenze) (1.8.9) |
| `market_trade_bot` | on | Fehlende Karten beim Tauschbot anzeigen (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | all | Die Abzeichen-Liste zeigt: `all` alle Abzeichen, `some` nur mit Karten beim Tauschbot, `complete` nur wenn der Tauschbot alle fehlenden Karten hat (1.9.1) |
| `market_trade_max_missing` | 0 | Mit diesem Filter: höchstens fehlende Karten (0 = egal) (1.9.1) |
| `market_trade_max_credits` | 0 | Mit diesem Filter: höchstens Guthaben je Karte (0 = egal) (1.9.1) |
| `market_trade_auto` | off | Den Tauschbot bei jedem Laden der Abzeichen mit abfragen (1.9.1) |
| `market_trade_details` | on | „Fehlende Karten“ liest auch die Seite des Spiels beim Tauschbot (1.9.1) |
| `market_trade_hours` | 6 | Den Bestand des Tauschbots verwenden für (Stunden) (1.9.1) |
| `inventory_filter` | {} | Filter (1.9.3) |
| `inventory_protect` | [] | Schützen / freigeben (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | „Alles verkaufen“ umfasst (1.9.3) |
| `inventory_keep_copies` | 0 | Exemplare jedes Gegenstands, die bleiben (1.9.3) |
| `inventory_keep_foil` | off | Glanzkarten nie verkaufen (1.9.3) |
| `inventory_min_price` | 0.03 | Niedrigster Preis, den der Käufer zahlt (1.9.3) |
| `inventory_review_above` | 2.0 | Über diesem Preis nur einzeln (0 = aus) (1.9.3) |
| `inventory_daily_items` | 0 | Höchstens Stück pro Tag (0 = ohne Grenze) (1.9.3) |
| `inventory_daily_value` | 0.0 | Höchstens Betrag pro Tag (0 = ohne Grenze) (1.9.3) |
| `inventory_fresh_hours` | 6 | Vor einem Verkauf Preise neu holen, die älter sind als (Stunden) (1.9.3) |
| `inventory_autoload` | on | Inventar laden, wenn diese Seite geöffnet wird (1.9.3) |
| `inventory_autoprice` | off | Preise gleich nach dem Laden holen (1.9.3) |
| `inventory_skip_games` | "" | Inventare dieser Spiele nicht laden (AppIDs) (1.9.3) |
| `inventory_load_pause` | 3.0 | Pause zwischen zwei Inventaren (Sekunden) (1.9.3) |
| `inventory_double` | market | Doppelklick (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Spalten (1.9.3) |
| `inventory_old_prices` | on | Alte Preise (grau) weiter zeigen, bis es neue gibt (2.3.8) |
| `inventory_worth` | on | Einmal am Tag aufschreiben, was das Inventar wert ist (2.3.8) |
| `inventory_history_auto` | off | Preisverlauf zusammen mit den Preisen laden (eine Frage mehr je Gegenstand) (2.3.8) |
| `inventory_update_days` | 1 | Meine Gegenstände (Inhalt und Preise) (2.4.4) |
| `inventory_history_hours` | 168 | Preisverlauf neu fragen nach (Stunden) (2.3.8) |
| `inventory_history_days` | 0 | Tage Verlauf je Gegenstand behalten (0 = alles) (2.3.8) |
| `inventory_log_keep` | off | Wie lange aufheben (2.4.0) |
| `inventory_log_own_days` | 60 | Eigene Anzahl Tage (ältere Einträge werden gelöscht) (2.4.0) |
| `inventory_log_counts` | on | Aufschreiben, wenn sich die Stückzahl ändert (2.4.0) |
| `inventory_log_prices` | on | Aufschreiben, wenn sich der Preis ändert (2.4.0) |
| `inventory_log_step` | change | Wie genau Preise verfolgt werden (2.4.0) |
| `inventory_log_auto_hours` | 24 | Inventar von selbst alle … Stunden lesen (0 = nur, wenn du auf Laden drückst) (2.4.0) |
| `inventory_log_auto_prices` | off | Dann auch die Preise abfragen (eine Frage je Gegenstand) (2.4.0) |
| `inventory_log_items` | {} | Diesen Gegenstand aufheben (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | Schnäppchen-Alarm |
| `wp_scope` | `all` | Wunschliste und Angebots-Alarm – Bescheid sagen bei: `all` = allen Spielen der Wunschliste / `own` = nur Spielen mit eigenem Wunschpreis (3.3.3) |
| `wp_low` | `off` | Wunschliste und Angebots-Alarm – Alle Spiele: auch beim Tiefstpreis: `off` = nein / `match` = wenn er erreicht ist / `new` = nur wenn er unterboten wird (3.3.3) |
| `wp_ends` | 0 | Wunschliste und Angebots-Alarm – … Stunden vor Ende eines Angebots erinnern (0 = nein) [0–168] (3.3.3) |
| `wp_desktop` | an | Wunschliste und Angebots-Alarm – Meldung auf diesem PC (3.3.3) |
| `wp_phone` | an | Wunschliste und Angebots-Alarm – Meldung auf dem Handy (3.3.3) |
| `savegame_dir` / `savegame_keep` | Datenordner / 10 | Spielstände |
| `asv_on` | aus | Spielstände automatisch sichern – Nach dem Spielen sichern (3.3.4) |
| `asv_keep` | 5 | Spielstände automatisch sichern – Automatische Sicherungen je Spiel (0 = alle) [0–999] (3.3.4) |
| `asv_scope` | `all` | Spielstände automatisch sichern – Welche Spiele: `all` = Alle, die ich spiele / `only` = Nur die in der Liste / `except` = Alle außer denen in der Liste (3.3.4) |
| `asv_games` | `[]` | Spielstände automatisch sichern – Liste der Spiele (AppIDs) (3.3.4) |
| `asv_wait` | 20 | Spielstände automatisch sichern – Sekunden Wartezeit nach dem Ende des Spiels [5–600] (3.3.4) |
| `asv_start` | aus | Spielstände automatisch sichern – Auch beim Start eines Spiels sichern (3.3.4) |
| `asv_every` | 0 | Spielstände automatisch sichern – Auch während des Spielens, alle … Minuten (0 = nein) [0–240] (3.3.4) |
| `asv_min` | 0 | Spielstände automatisch sichern – Erst ab … Minuten Spielzeit [0–120] (3.3.4) |
| `asv_days` | 0 | Spielstände automatisch sichern – Automatische Sicherungen nach … Tagen löschen (0 = nie) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Spielstände automatisch sichern – Spiele mit Spielständen über … MB auslassen [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Spielstände automatisch sichern – Platz für alle automatischen Sicherungen zusammen in MB (0 = keine Grenze) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Spielstände automatisch sichern – Meldungen über automatische Sicherungen: `trouble` = Nur wenn etwas schiefging / `all` = Nach jeder Sicherung / `none` = Nie (3.3.4) |
| `asv_desktop` | an | Spielstände automatisch sichern – Meldung auf diesem PC (3.3.4) |
| `asv_phone` | an | Spielstände automatisch sichern – Meldung auf dem Handy (3.3.4) |
| `lv_on` | aus | Steam-Level – Regelmäßig nach meinem Level sehen (3.3.5) |
| `lv_hours` | 12 | Steam-Level – Nachschauen alle (Stunden) [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam-Level – Ziel: `next` = Das nächste Level / `ten` = Der nächste volle Zehner (neue Vitrine) / `own` = Ein eigenes Level (3.3.5) |
| `lv_own` | 100 | Steam-Level – Mein Ziel: Level [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam-Level – Abzeichen bis zu dieser Stufe herstellen [1–5] (3.3.5) |
| `lv_foil` | aus | Steam-Level – Auch Glanzabzeichen (teuer) (3.3.5) |
| `lv_skip_drops` | an | Steam-Level – Spiele auslassen, die noch gratis Karten abwerfen (3.3.5) |
| `lv_step` | 0 | Steam-Level – Höchstens für eine Abzeichen-Stufe (0 = egal) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam-Level – Höchstens insgesamt (0 = egal) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam-Level – So viele Sets auf einmal ausrechnen [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam-Level – Bescheid sagen: `up` = Bei jedem neuen Level / `goal` = Nur wenn mein eigenes Ziel erreicht ist / `none` = Nie (3.3.5) |
| `lv_desktop` | an | Steam-Level – Meldung auf diesem PC (3.3.5) |
| `lv_phone` | an | Steam-Level – Meldung auf dem Handy (3.3.5) |
| `sc_on` | aus | Steam-Check – Steam regelmäßig prüfen (3.3.7) |
| `sc_tell` | `changed` | Steam-Check – Melden bei: `changed` = Nur wenn Steam etwas umgebaut hat / `all` = Auch bei abgelaufener Anmeldung, falschem Key oder Störung / `none` = Nie (3.3.7) |
| `sc_hours` | 24 | Steam-Check – Nachschauen alle (Stunden) [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam-Check – Erst melden nach so vielen Prüfungen hintereinander [1–5] (3.3.7) |
| `sc_well` | an | Steam-Check – Auch melden, wenn es wieder geht (3.3.7) |
| `sc_pause` | 1 | Steam-Check – Pause zwischen zwei Fragen (Sekunden) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam-Check – Eine Antwort gilt als langsam ab (Sekunden, 0 = nie) [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam-Check – Wonach Steam gefragt wird: `price` = Preise im Shop / `dlcs` = DLCs eines Spiels (3.4.9) / `details` = Angaben zu einem Spiel / `page` = Shopseite eines Spiels / `search` = Suche nach Gratis-Spielen / `tags` = Namen der Schlagwörter / `rare` = Wie selten Achievements sind / `sets` = Achievement-Liste mit Sets / `news` = Neuigkeiten eines Spiels / `players` = Wie viele ein Spiel spielen (3.5.2) / `mods` = Versionen von Workshop-Mods (3.5.9) / `servers` = Liste der Steam-Server / `market` = Preise auf dem Markt / `library` = Deine Spiele mit Stunden / `counts` = Deine Achievements je Spiel / `trophies` = Wie selten deine Achievements sind (3.4.3) / `level` = Dein Level und deine Abzeichen / `profile` = Dein Profil / `wishes` = Deine Wunschliste / `friends` = Deine Freundesliste / `owned` = Was deinem Konto gehört / `licences` = Deine Lizenzen / `history` = Dein Kaufverlauf / `cloud` = Dateien in der Steam-Cloud (3.5.3) / `badges` = Deine Abzeichenseite mit Karten / `inventory` = Dein Inventar / `wallet` = Währung und Gebühren deines Guthabens / `listings` = Deine Angebote auf dem Markt / `boosters` = Seite zum Herstellen von Booster-Packs / `family` = Deine Steam-Familie / `devices` = Geräte, die bei Steam angemeldet sind (3.3.7) |
| `sc_desktop` | an | Steam-Check – Meldung auf diesem PC (3.3.7) |
| `sc_phone` | an | Steam-Check – Meldung auf dem Handy (3.3.7) |
| `ssg_on` | aus | Screenshots automatisch kopieren – Neue Screenshots von selbst kopieren (3.3.8) |
| `ssg_dir` | `""` | Screenshots automatisch kopieren – Ordner für die Kopien. Leer = „Steam-Screenshots“ in deinen Bildern. Wählst du einen Ordner, den deine Cloud abgleicht, zum Beispiel Proton Drive oder OneDrive, landen die Bilder von allein auch dort. (3.3.8) |
| `ssg_layout` | `game` | Screenshots automatisch kopieren – So werden die Kopien sortiert: `game` = Ein Ordner je Spiel / `game_year` = Spiel, darin Jahr / `year_game` = Jahr, darin Spiel / `month` = Ein Ordner je Monat / `flat` = Alle in einem Ordner (3.3.8) |
| `ssg_scope` | `all` | Screenshots automatisch kopieren – Welche Spiele: `all` = Alle, die ich spiele / `only` = Nur die in der Liste / `except` = Alle außer denen in der Liste (3.3.8) |
| `ssg_games` | `[]` | Screenshots automatisch kopieren – Liste der Spiele (AppIDs) (3.3.8) |
| `ssg_play` | an | Screenshots automatisch kopieren – Nachsehen, wenn ich ein Spiel beende (3.3.8) |
| `ssg_wait` | 10 | Screenshots automatisch kopieren – Sekunden Wartezeit nach dem Ende des Spiels [5–600] (3.3.8) |
| `ssg_every` | 60 | Screenshots automatisch kopieren – Außerdem alle … Minuten nachsehen (0 = nein) [0–1440] (3.3.8) |
| `ssg_start` | an | Screenshots automatisch kopieren – Auch nach dem Programmstart nachsehen (3.3.8) |
| `ssg_past` | an | Screenshots automatisch kopieren – Auch die älteren Bilder kopieren (3.3.8) |
| `ssg_readable` | an | Screenshots automatisch kopieren – Dateien nach Spiel und Datum benennen (3.3.8) |
| `ssg_hidden` | aus | Screenshots automatisch kopieren – Auch Bilder ausgeblendeter Spiele kopieren (3.3.8) |
| `ssg_accounts` | aus | Screenshots automatisch kopieren – Bilder aller Steam-Konten auf diesem PC (3.3.8) |
| `ssg_free_mb` | 1000 | Screenshots automatisch kopieren – Mindestens … MB auf dem Laufwerk frei lassen (0 = nicht prüfen) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Screenshots automatisch kopieren – Meldungen über kopierte Screenshots: `trouble` = Nur wenn etwas schiefging / `all` = Immer wenn etwas kopiert wurde / `none` = Nie (3.3.8) |
| `ssg_desktop` | an | Screenshots automatisch kopieren – Meldung auf diesem PC (3.3.8) |
| `ssg_phone` | an | Screenshots automatisch kopieren – Meldung auf dem Handy (3.3.8) |
| `room_on` | aus | Platz schaffen auf vollen Laufwerken – Laufwerke beobachten und Bescheid sagen, wenn eins fast voll ist (3.4.0) |
| `room_mode` | `gb` | Platz schaffen auf vollen Laufwerken – Ein Laufwerk gilt als fast voll: `gb` = unter einer Anzahl GB / `percent` = unter einem Anteil des Laufwerks (3.4.0) |
| `room_gb` | 50 | Platz schaffen auf vollen Laufwerken – Melden unter … GB frei [1–100000] (3.4.0) |
| `room_percent` | 10 | Platz schaffen auf vollen Laufwerken – Melden unter … Prozent frei [1–90] (3.4.0) |
| `room_goal` | 100 | Platz schaffen auf vollen Laufwerken – So viele GB sollen am Ende frei sein [1–100000]. Das Programm markiert nur so viele Spiele, wie dafür nötig sind. Bei kleinen Laufwerken verlangt es höchstens 90 Prozent. (3.4.0) |
| `room_order` | `mix` | Platz schaffen auf vollen Laufwerken – Zuerst vorschlagen: `mix` = Groß und lange nicht gespielt / `old` = Am längsten nicht gespielt / `size` = Die größten / `hours` = Die mit den wenigsten eigenen Stunden (3.4.0) |
| `room_real` | an | Platz schaffen auf vollen Laufwerken – Mein Idlen vorher herausrechnen. Abziehen lassen sich nur Läufe, die dieses Programm notiert hat. Ohne diese Option gilt ein gestern geidletes Spiel als gestern gespielt. (3.4.0) |
| `room_rest` | 90 | Platz schaffen auf vollen Laufwerken – Spiele, die in den letzten … Tagen wirklich liefen, bleiben (0 = egal) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Platz schaffen auf vollen Laufwerken – Noch nie gespielte bleiben … Tage nach Installation oder Update [0–365] (3.4.0) |
| `room_hours` | 0 | Platz schaffen auf vollen Laufwerken – Spiele ab … eigenen Stunden bleiben (0 = egal) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Platz schaffen auf vollen Laufwerken – Spiele unter … MB nicht vorschlagen [0–1000000] (3.4.0) |
| `room_leftovers` | an | Platz schaffen auf vollen Laufwerken – Zuerst zählen, was Steam vergessen hat. Shader-Cache, Workshop-Dateien und Downloads von Spielen, die nicht mehr installiert sind. Unter „Reste“ kommen sie in den Papierkorb, dann müssen weniger Spiele weichen. (3.4.0) |
| `room_never` | `[]` | Platz schaffen auf vollen Laufwerken – Diese Spiele nie vorschlagen. AppIDs, durch Kommas getrennt. In der Liste im Fenster und in der Handy-App gibt es dafür einen Knopf. (3.4.0) |
| `room_skip` | `""` | Platz schaffen auf vollen Laufwerken – Diese Laufwerke in Ruhe lassen. Zum Beispiel D: oder /media/games, mehrere durch Semikolon getrennt. (3.4.0) |
| `room_every` | 60 | Platz schaffen auf vollen Laufwerken – Alle … Minuten nachsehen [5–1440] (3.4.0) |
| `room_again` | 7 | Platz schaffen auf vollen Laufwerken – Nach … Tagen noch einmal erinnern (0 = nur einmal) [0–365] (3.4.0) |
| `room_desktop` | an | Platz schaffen auf vollen Laufwerken – Meldung auf diesem PC (3.4.0) |
| `room_phone` | an | Platz schaffen auf vollen Laufwerken – Meldung auf dem Handy (3.4.0) |
| `diary_on` | an | Spieltagebuch – Tagebuch führen (3.4.1) |
| `diary_min` | 3 | Spieltagebuch – Kürzere Sitzungen zählen nicht (Minuten) [0–120] (3.4.1) |
| `diary_gap` | 10 | Spieltagebuch – Eine Pause bis … Minuten ist noch dieselbe Sitzung [0–240]. Für einen Neustart oder Absturz. Die Pause selbst zählt nicht als Spielzeit. (3.4.1) |
| `diary_break` | 0 | Spieltagebuch – Nach … Minuten an eine Pause erinnern (0 = nie) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Spieltagebuch – Bescheid geben, wenn ich an einem Tag … Minuten gespielt habe (0 = nie) [0–1440] (3.4.1) |
| `diary_report` | `none` | Spieltagebuch – Zusammenfassung schicken: `none` = Nie / `week` = Jede Woche, am Montag / `month` = Jeden Monat, am Ersten (3.4.1) |
| `diary_max` | 24 | Spieltagebuch – Längere Sitzungen zählen nicht (Stunden) [0–168]. Da hat jemand vergessen, das Spiel zu schließen. 0 = jede Sitzung zählt. (3.4.1) |
| `diary_day` | 0 | Spieltagebuch – Ein Tag beginnt um … Uhr [0–12]. Mit 5 gehört eine Nacht bis um vier noch zum Abend davor. (3.4.1) |
| `diary_never` | `[]` | Spieltagebuch – Nicht ins Tagebuch. AppIDs, durch Kommas getrennt: zum Beispiel Programme von Steam, die den ganzen Tag laufen. (3.4.1) |
| `diary_keep` | 0 | Spieltagebuch – Sitzungen nach … Tagen vergessen [0–36500]. 0 = für immer behalten. Vergessenes lässt sich nicht zurückholen. (3.4.1) |
| `diary_break_again` | 30 | Spieltagebuch – … und wieder alle … Minuten (0 = nur einmal) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Spieltagebuch – Zusammenfassung nicht vor … Uhr [0–23] (3.4.1) |
| `diary_desktop` | an | Spieltagebuch – Meldung auf diesem PC (3.4.1) |
| `diary_phone` | an | Spieltagebuch – Meldung auf dem Handy (3.4.1) |
| `trophy_own` | aus | Trophäenschrank – Nur Spiele ohne Hilfe dieses Programms. Lässt jedes Spiel weg, in dem der Achievements-Modus je lief oder das er abgeschlossen hat, soweit sich das Programm erinnert. (3.4.3) |
| `trophy_on` | aus | Trophäenschrank – Von selbst nach neuen sehen (3.4.3) |
| `trophy_hours` | 24 | Trophäenschrank – Alle … Stunden nachsehen [1–336] (3.4.3) |
| `trophy_tell` | `none` | Trophäenschrank – Melden, wenn ein seltenes dazukommt: `none` = Nie / `own` = Nur Spiele ohne Hilfe dieses Programms / `all` = Alle Spiele (3.4.3) |
| `trophy_rare` | 5 | Trophäenschrank – Selten für eine Meldung: bis … % der Spieler [0.1–50] (3.4.3) |
| `trophy_secret` | an | Trophäenschrank – Text versteckter Achievements zeigen (3.4.3) |
| `trophy_zero` | an | Trophäenschrank – Achievements mit 0,0 % mitzählen. Steam schreibt auch dann 0,0 %, wenn ein Achievement brandneu ist oder seine Zahlen kaputt sind. (3.4.3) |
| `trophy_per_game` | 0 | Trophäenschrank – Höchstens … je Spiel in der Liste [0–50]. 0 = die 50 seltensten je Spiel. Die Summen zählen immer alle. (3.4.3) |
| `trophy_most` | 0 | Trophäenschrank – Spiele mit mehr als … Achievements weglassen [0–10000]. 0 = keine Grenze. Manche Spiele werfen Tausende davon für nichts hinterher. (3.4.3) |
| `trophy_skip` | `[]` | Trophäenschrank – Diese Spiele weglassen. AppIDs, mit Komma getrennt. Sie zählen weder in der Liste noch in den Summen. (3.4.3) |
| `trophy_days` | 30 | Trophäenschrank – Prozente nach … Tagen neu lesen [1–365]. Dazwischen wird nur nach Spielen mit neuen Achievements gefragt. Das erspart Steam und dir bei einer großen Bibliothek viel Wartezeit. (3.4.3) |
| `trophy_batch` | 50 | Trophäenschrank – Spiele je Anfrage an Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Trophäenschrank – Pause zwischen zwei Anfragen, Sekunden [0.5–30] (3.4.3) |
| `trophy_desktop` | an | Trophäenschrank – Meldung auf diesem PC (3.4.3) |
| `trophy_phone` | an | Trophäenschrank – Meldung auf dem Handy (3.4.3) |
| `pile_on` | an | Stapel der Schande – Den Stapel im Auge behalten. Sieht ein paarmal am Tag nach und notiert einmal am Tag, wie hoch der Stapel ist, für das Diagramm und die Meldungen. Steam wird dafür nichts gefragt. (3.4.4) |
| `pile_touch` | 15 | Stapel der Schande – Weniger als … Minuten wirklich gespielt = nie angefasst [0–600] (3.4.4) |
| `pile_rest` | 60 | Stapel der Schande – Liegen geblieben nach … Tagen ohne Spielen [1–3650] (3.4.4) |
| `pile_time` | `main` | Stapel der Schande – Welche Durchspielzeit zählt: `main` = Story (empfohlen) / `extra` = Story mit Extras / `full` = Alles (100 %). Fehlt sie, gilt die nächstliegende andere. Deine eigenen Zeiten gewinnen immer. (3.4.4) |
| `pile_done` | 100 | Stapel der Schande – Durchgespielt ab … % der Durchspielzeit [10–500]. Steam verrät nicht, ob du den Abspann gesehen hast, also müssen die Stunden reichen. Stimmt es bei einem Spiel nicht, stell es in der Liste von Hand ein. (3.4.4) |
| `pile_full` | an | Stapel der Schande – Alle Achievements = gemeistert. Nur wenn du sie selbst freigeschaltet hast. Spiele, in denen dieses Programm Achievements freigeschaltet hat, zählen nicht, und nie gespielte auch nicht. Schummeln gilt nicht. (3.4.4) |
| `pile_guess` | 0 | Stapel der Schande – Spiele ohne bekannte Zeit: … Stunden annehmen (0 = offen lassen) [0–1000]. Gilt für die Restzeit und für „durchgespielt“. Solche Zeiten tragen ein ~. (3.4.4) |
| `pile_igdb` | an | Stapel der Schande – IGDB nach fehlenden Zeiten fragen. Nur mit deinem eigenen kostenlosen IGDB-Schlüssel, demselben wie für die Durchspielzeiten in der Bibliothek. Ohne ihn zählen nur gespeicherte und eigene Zeiten. (3.4.4) |
| `pile_going` | an | Stapel der Schande – Was ich gerade spiele, liegt auch auf dem Stapel (3.4.4) |
| `pile_free` | aus | Stapel der Schande – Gratis-Spiele mitzählen (3.4.4) |
| `pile_family` | aus | Stapel der Schande – Aus der Steam-Familie geliehene Spiele mitzählen (3.4.4) |
| `pile_never` | `[]` | Stapel der Schande – Nicht auf den Stapel. AppIDs, durch Kommas getrennt: zum Beispiel Benchmarks und Werkzeuge. (3.4.4) |
| `pile_order` | `near` | Stapel der Schande – Was als Nächstes durchspielen: `near` = Am weitesten gespielt zuerst / `short` = Am schnellsten fertig zuerst / `old` = Am längsten wartend zuerst / `long` = Größte Brocken zuerst (3.4.4) |
| `pile_next_max` | 0 | Stapel der Schande – Nur Spiele mit höchstens … Stunden Rest vorschlagen (0 = alle) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Stapel der Schande – Ich spiele … Stunden pro Woche (0 = ausrechnen) [0–168]. Kommt aus deinem Spieltagebuch, oder aus den letzten zwei Wochen bei Steam, solange das Tagebuch noch jung ist. Idlen ist nicht Spielen. (3.4.4) |
| `pile_pace_days` | 30 | Stapel der Schande – Aus den letzten … Tagen ausrechnen [7–365] (3.4.4) |
| `pile_cheer` | aus | Stapel der Schande – Bescheid geben, wenn ich ein Spiel durch habe (3.4.4) |
| `pile_report` | `none` | Stapel der Schande – Zusammenfassung schicken: `none` = Nie / `week` = Jede Woche, am Montag / `month` = Jeden Monat, am Ersten (3.4.4) |
| `pile_hour` | 9 | Stapel der Schande – Zusammenfassung nicht vor … Uhr [0–23] (3.4.4) |
| `pile_desktop` | an | Stapel der Schande – Meldung auf diesem PC (3.4.4) |
| `pile_phone` | an | Stapel der Schande – Meldung auf dem Handy (3.4.4) |
| `gone_on` | an | Nicht mehr zu kaufen – Den Shop von selbst beobachten. Nur so ist der Tag bekannt, an dem ein Spiel verschwindet. Das kostet eine Anfrage an Steam je 200 Spiele, ohne Schlüssel und ohne Anmeldung. (3.4.7) |
| `gone_tell` | `none` | Nicht mehr zu kaufen – Melden: `none` = Nie / `gone` = Wenn ein Spiel verschwindet / `both` = Wenn eines verschwindet oder zurückkommt (3.4.7) |
| `gone_order` | `newest` | Nicht mehr zu kaufen – Reihenfolge der Liste: `newest` = Zuletzt Verschwundenes zuerst / `name` = Nach Name / `hours` = Meistgespieltes zuerst (3.4.7) |
| `gone_wishes` | aus | Nicht mehr zu kaufen – Auch meine Wunschliste beobachten. Was dort verschwindet, kannst du bei Steam gar nicht mehr kaufen. Solche Spiele tragen in der Liste ein Herz. (3.4.7) |
| `gone_elsewhere` | an | Nicht mehr zu kaufen – Prüfen, ob es in einem anderen Land noch verkauft wird. Fragt zu den fehlenden Spielen den Shop der USA (in den USA den britischen). Was es dort gibt, steht als "nicht in deinem Land" in der Liste. Dein Land ist das, das bei der Wunschliste eingestellt ist. (3.4.7) |
| `gone_apps` / `gone_tools` | aus / aus | Nicht mehr zu kaufen – Auch Programme / Auch Werkzeuge (4.0.6) |
| `gone_demos` | aus | Nicht mehr zu kaufen – Auch Demos und Testversionen. Die gab es nie einzeln zu kaufen. Ist die Shopseite weg, verrät nur noch der Name, was es war, zum Beispiel "Playtest" oder "Demo". (4.0.6) |
| `gone_family` | aus | Nicht mehr zu kaufen – Aus der Steam-Familie geliehene Spiele mitzählen (3.4.7) |
| `gone_sure` | 12 | Nicht mehr zu kaufen – Erst zählen, wenn es nach … Stunden immer noch fehlt [0–72]. Steams Shop hat ab und zu einen schlechten Tag. 0 = schon der erste Blick zählt. (3.4.7) |
| `gone_hours` | 24 | Nicht mehr zu kaufen – Alle … Stunden nachsehen [6–336] (3.4.7) |
| `gone_batch` | 200 | Nicht mehr zu kaufen – Spiele je Anfrage an Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Nicht mehr zu kaufen – Pause zwischen zwei Anfragen, Sekunden [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Nicht mehr zu kaufen – Diese Spiele weglassen. AppIDs, mit Komma getrennt. Sie zählen weder in der Liste noch in den Summen. (3.4.7) |
| `gone_desktop` | an | Nicht mehr zu kaufen – Meldung auf diesem PC (3.4.7) |
| `gone_phone` | an | Nicht mehr zu kaufen – Meldung auf dem Handy (3.4.7) |
| `addon_on` | an | DLCs deiner Spiele – Preise von selbst aktuell halten. Eine Anfrage an Steam je 200 Spiele und je 200 DLCs, ohne Schlüssel und ohne Anmeldung. (3.4.9) |
| `addon_tell` | `none` | DLCs deiner Spiele – Melden: `none` = Nie / `sale` = Wenn ein fehlendes DLC im Angebot ist / `new` = Wenn es ein neues DLC gibt / `both` = Beides (3.4.9) |
| `addon_cut` | 50 | DLCs deiner Spiele – Ab diesem Rabatt in % [1–100] (3.4.9) |
| `addon_max` | 0 | DLCs deiner Spiele – Nur bis zu diesem Preis (0 = egal) [0–1000]. In der Währung deines Shops. Das gilt nur für Meldungen, die Liste zeigt immer alles. (3.4.9) |
| `addon_order` | `cut` | DLCs deiner Spiele – Reihenfolge der Liste: `cut` = Größter Rabatt zuerst / `price` = Billigstes zuerst / `name` = Nach Name / `game` = Nach Spiel / `newest` = Neueste zuerst (3.4.9) |
| `addon_games_order` | `near` | DLCs deiner Spiele – Reihenfolge der Spiele: `near` = Wo am wenigsten fehlt zuerst / `cost` = Am billigsten vollständig zuerst / `name` = Nach Name / `hours` = Meistgespieltes zuerst (3.4.9) |
| `addon_music` | an | DLCs deiner Spiele – Soundtracks mitzählen (3.4.9) |
| `addon_soon` | aus | DLCs deiner Spiele – Auch angekündigte DLCs zeigen (3.4.9) |
| `addon_off` | aus | DLCs deiner Spiele – Auch DLCs zeigen, die es nicht zu kaufen gibt. Sie zählen nie als fehlend, denn so könnte niemand ein Spiel vollständig bekommen. (3.4.9) |
| `addon_family` | aus | DLCs deiner Spiele – Aus der Steam-Familie geliehene Spiele mitzählen (3.4.9) |
| `addon_played` | 0 | DLCs deiner Spiele – Nur Spiele mit mindestens … Stunden [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLCs deiner Spiele – Alle … Stunden nachsehen [6–336] (3.4.9) |
| `addon_days` | 7 | DLCs deiner Spiele – Alle … Tage nach neuen DLCs suchen [1–90] (3.4.9) |
| `addon_batch` | 200 | DLCs deiner Spiele – Spiele je Anfrage an Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLCs deiner Spiele – Pause zwischen zwei Anfragen, Sekunden [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLCs deiner Spiele – Diese Spiele weglassen. AppIDs von Spielen oder einzelnen DLCs, mit Komma getrennt. Sie zählen weder in der Liste noch in den Summen. (3.4.9) |
| `addon_desktop` | an | DLCs deiner Spiele – Meldung auf diesem PC (3.4.9) |
| `addon_phone` | an | DLCs deiner Spiele – Meldung auf dem Handy (3.4.9) |
| `lo_on` | an | Startoptionen – Von selbst nachsehen. Liest die eine Datei auf diesem PC. Steam wird nichts gefragt. (3.5.0) |
| `lo_auto` | an | Startoptionen – Änderungen schreiben, sobald Steam zu ist. Aus: Sie warten, bis du „Jetzt schreiben“ drückst. Steam wird dafür nie beendet. (3.5.0) |
| `lo_notice` | an | Startoptionen – Notieren, was außerhalb dieses Programms geändert wird. Ohne das lässt sich nichts zurückholen, was Steam vergessen hat. (3.5.0) |
| `lo_order` | `name` | Startoptionen – Reihenfolge der Liste: `name` = Nach Name / `hours` = Meistgespieltes zuerst / `changed` = Zuletzt geändert zuerst (3.5.0) |
| `lo_minutes` | 60 | Startoptionen – Alle … Minuten nachsehen [5–1440] (3.5.0) |
| `lo_wait` | 10 | Startoptionen – Nach dem Beenden von Steam … Sekunden warten [0–120] (3.5.0) |
| `lo_hints` | an | Startoptionen – Sagen, was nach einem Versehen aussieht. Ein offenes Anführungszeichen, ein Wort doppelt, %command% fehlt. Nur Hinweise: Was ein Spiel versteht, weiß es allein. (3.5.0) |
| `lo_tools` | aus | Startoptionen – Auch, was nicht in deiner Bibliothek ist. Zurückgegebene Spiele und Werkzeuge hinterlassen oft ihre Startoptionen. Steam nennt hier nur ihre Nummer. (3.5.0) |
| `lo_keep` | 365 | Startoptionen – Änderungen … Tage aufheben (0 = für immer) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Startoptionen – Kopien von Steams Datei [1–50]. Vor jedem Schreiben entsteht eine. Werden es mehr, geht die älteste. (3.5.0) |
| `lo_desktop` | an | Startoptionen – Meldung auf diesem PC (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Startoptionen – Als Vorlage merken (3.5.0) |
| `players_on` | an | Spielerzahlen – Von selbst nachsehen. Steam antwortet je Anfrage nur für ein Spiel. Eine große Bibliothek wird deshalb in Häppchen über den Tag verteilt abgefragt, ohne Schlüssel und ohne Anmeldung. (3.5.2) |
| `players_hours` | 24 | Spielerzahlen – Alle … Stunden nachsehen [3–336] (3.5.2) |
| `players_tell` | `none` | Spielerzahlen – Melden: `none` = Nie / `wake` = Wenn ein Spiel aufwacht / `fall` = Wenn ein Spiel einschläft / `both` = Beides (3.5.2) |
| `players_order` | `most` | Spielerzahlen – Reihenfolge der Liste: `most` = Meiste Spieler zuerst / `least` = Wenigste Spieler zuerst / `change` = Größter Unterschied zuerst / `name` = Nach Name / `hours` = Meistgespieltes zuerst (3.5.2) |
| `players_tiny` | 20 | Spielerzahlen – Kaum jemand: weniger als … Spieler [2–1000] (3.5.2) |
| `players_big` | 10000 | Spielerzahlen – Volles Haus: ab … Spielern [100–1000000] (3.5.2) |
| `players_rise` | 200 | Spielerzahlen – Wacht auf: mindestens … % mehr als üblich [20–5000] (3.5.2) |
| `players_fall` | 70 | Spielerzahlen – Schläft ein: mindestens … % weniger als üblich [20–95] (3.5.2) |
| `players_least` | 50 | Spielerzahlen – … und um mindestens so viele Spieler [1–100000]. Von einem Spieler auf vier wäre sonst ein Ansturm von 300 %. (3.5.2) |
| `players_days` | 14 | Spielerzahlen – Üblich ist die Mitte der letzten … Tage [3–60]. Das Programm braucht erst drei eigene Tage, bevor es sagen kann, was für ein Spiel üblich ist. (3.5.2) |
| `players_sure` | 3 | Spielerzahlen – Erst zählen, wenn es nach … Stunden immer noch so ist [0–72]. Um vier Uhr morgens ist jedes Spiel still. 0 = schon der erste Blick zählt. (3.5.2) |
| `players_played` | aus | Spielerzahlen – Nur Spiele, die ich schon gespielt habe (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | aus / aus / aus | Spielerzahlen – Auch Programme / Auch Werkzeuge / Auch Demos (4.0.6) |
| `players_family` | an | Spielerzahlen – Aus der Steam-Familie geliehene Spiele mitzählen (3.5.2) |
| `players_skip` | `[]` | Spielerzahlen – Diese Spiele weglassen. AppIDs, mit Komma getrennt. Sie zählen weder in der Liste noch in den Summen. (3.5.2) |
| `players_batch` | 200 | Spielerzahlen – Spiele je Durchgang [20–2000]. So viele Spiele fragt ein automatischer Durchgang ab, die nächsten folgen 15 Minuten später. Der Knopf fragt alle ab. (3.5.2) |
| `players_pause` | 1.5 | Spielerzahlen – Pause zwischen zwei Anfragen, Sekunden [0.5–30] (3.5.2) |
| `players_keep` | 60 | Spielerzahlen – Tageszahlen … Tage behalten [7–365] (3.5.2) |
| `players_desktop` | an | Spielerzahlen – Meldung auf diesem PC (3.5.2) |
| `players_phone` | an | Spielerzahlen – Meldung auf dem Handy (3.5.2) |
| `cl_on` | an | Spielstände in der Steam-Cloud – Liste aktuell halten. Braucht den Web-Login der Gratis-Pakete und jedes Mal eine einzige Anfrage an Steam. (3.5.3) |
| `cl_days` | 3 | Spielstände in der Steam-Cloud – Alle … Tage nachsehen [1–90] (3.5.3) |
| `cl_copy` | aus | Spielstände in der Steam-Cloud – Neue und geänderte Dateien von selbst kopieren. Beim ersten Mal kann das dauern: Jedes Spiel kostet eine Anfrage, jede Datei einen Download. (3.5.3) |
| `cl_dir` | `""` | Spielstände in der Steam-Cloud – Ordner für die Kopien. Leer = „Steam-Cloud“ in deinen Dokumenten. Jedes Spiel bekommt einen eigenen Ordner. (3.5.3) |
| `cl_scope` | `all` | Spielstände in der Steam-Cloud – Welche Spiele: `all` = Alle mit Dateien in der Cloud / `only` = Nur die in der Liste / `except` = Alle außer denen in der Liste / `absent` = Nur Spiele, die hier nicht installiert sind (3.5.3) |
| `cl_games` | `[]` | Spielstände in der Steam-Cloud – Liste der Spiele (AppIDs). Zahlen mit Kommas, zum Beispiel 620, 440. Die AppID steht in der Adresse der Shopseite. (3.5.3) |
| `cl_hidden` | aus | Spielstände in der Steam-Cloud – Auch Dateien ausgeblendeter Spiele kopieren. Ihr Name stünde dann für jeden sichtbar auf einem Ordner. (3.5.3) |
| `cl_keep` | 3 | Spielstände in der Steam-Cloud – Ältere Fassungen je Datei aufheben [0–50]. Sie liegen im Ordner „_old“ des Spiels. 0 = die neue Fassung ersetzt die alte. (3.5.3) |
| `cl_recheck` | 14 | Spielstände in der Steam-Cloud – Nach … Tagen jedes Spiel noch einmal ansehen [1–365]. Steams Liste zeigt nur Anzahl und gerundete Größe. So wird auch eine Datei gefunden, die sich geändert hat, ohne größer zu werden. (3.5.3) |
| `cl_file_mb` | 500 | Spielstände in der Steam-Cloud – Dateien über … MB weglassen [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Spielstände in der Steam-Cloud – Mindestens … MB auf dem Laufwerk frei lassen (0 = nicht prüfen) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Spielstände in der Steam-Cloud – Pause zwischen zwei Anfragen, Sekunden [0.5–30] (3.5.3) |
| `cl_order` | `size` | Spielstände in der Steam-Cloud – Reihenfolge der Liste: `size` = Größte zuerst / `name` = Nach Name / `files` = Meiste Dateien zuerst / `copied` = Zuletzt kopierte zuerst (3.5.3) |
| `cl_tell` | `trouble` | Spielstände in der Steam-Cloud – Meldungen über kopierte Dateien: `trouble` = Nur wenn etwas schiefging / `all` = Immer wenn etwas kopiert wurde / `none` = Nie (3.5.3) |
| `cl_desktop` | an | Spielstände in der Steam-Cloud – Meldung auf diesem PC (3.5.3) |
| `cl_phone` | an | Spielstände in der Steam-Cloud – Meldung auf dem Handy (3.5.3) |
| `jot_tell` | `none` | Merkzettel – Erinnern: `none` = Nie / `start` = Wenn ein Spiel startet / `stop` = Wenn ein Spiel endet / `both` = Beides. Beim Start eines Spiels erscheint seine Notiz, am Ende wirst du gefragt, wo du aufgehört hast. Spiele, die dieses Programm idlet, zählen nicht. (3.5.5) |
| `jot_scale` | `stars` | Merkzettel – Noten als: `stars` = Fünf Sterne, auch halbe / `ten` = 1 bis 10 / `hundred` = 1 bis 100 (3.5.5) |
| `jot_order` | `changed` | Merkzettel – Reihenfolge der Liste: `changed` = Zuletzt geändert zuerst / `name` = Nach Name / `rating` = Beste Note zuerst / `hours` = Meistgespieltes zuerst (3.5.5) |
| `jot_pinned` | aus | Merkzettel – Nur an angeheftete Spiele erinnern (3.5.5) |
| `jot_known` | aus | Merkzettel – Am Ende nur fragen, wenn das Spiel schon eine Notiz hat (3.5.5) |
| `jot_after` | 10 | Merkzettel – Erst nach so vielen Minuten Spielzeit fragen [0–600] (3.5.5) |
| `jot_again` | 60 | Merkzettel – Dieselbe Notiz frühestens nach … Minuten wieder zeigen [0–1440] (3.5.5) |
| `jot_show` | 300 | Merkzettel – Zeichen der Notiz in einer Meldung [20–1000] (3.5.5) |
| `jot_never` | `[]` | Merkzettel – An diese Spiele nie erinnern (AppIDs, mit Komma getrennt) (3.5.5) |
| `jot_desktop` | an | Merkzettel – Meldung auf diesem PC (3.5.5) |
| `jot_phone` | aus | Merkzettel – Meldung auf dem Handy. Die Meldung nennt das Spiel und sagt, dass es eine Notiz gibt. Was du geschrieben hast, steht nicht darin. (3.5.5) |
| `shops_on` | aus | Spiele aus anderen Läden – Die Listen von selbst einlesen. Nur für Meldungen nötig. Ohne das werden die Dateien gelesen, wenn du die Seite öffnest. (3.5.6) |
| `shops_hours` | 24 | Spiele aus anderen Läden – Alle … Stunden nachsehen [1–336] (3.5.6) |
| `shops_tell` | `none` | Spiele aus anderen Läden – Melden: `none` = Nie / `double` = Wenn ich ein Spiel doppelt habe / `wish` = Wenn mir ein Wunsch woanders schon gehört / `both` = Beides (3.5.6) |
| `shops_order` | `name` | Spiele aus anderen Läden – Reihenfolge der Liste: `name` = Nach Name / `shop` = Nach Laden / `hours` = Meistgespieltes zuerst (3.5.6) |
| `shops_epic` | an | Spiele aus anderen Läden – Epic Games Launcher. Kennt deine installierten Spiele und meistens auch den Rest deiner Epic-Bibliothek. (3.5.6) |
| `shops_galaxy` | an | Spiele aus anderen Läden – GOG Galaxy (3.5.6) |
| `shops_linked` | an | Spiele aus anderen Läden – Auch was mit GOG Galaxy verknüpft ist. Hast du in Galaxy Epic, Xbox, Ubisoft oder andere verknüpft, stehen auch deren Spiele in der Liste. Steam bleibt außen vor. (3.5.6) |
| `shops_heroic` | an | Spiele aus anderen Läden – Heroic Games Launcher. Kennt Epic, GOG und Amazon, auch unter Linux und auf dem Mac. (3.5.6) |
| `shops_amazon` | an | Spiele aus anderen Läden – Amazon Games (3.5.6) |
| `shops_loose` | an | Spiele aus anderen Läden – Beim Vergleich die Edition weglassen. "Ultimate Edition" oder "GOTY" hinter dem Namen zählt nicht. Solche Treffer tragen ein "wohl". Remaster bleiben eigene Spiele. (3.5.6) |
| `shops_family` | aus | Spiele aus anderen Läden – Aus der Steam-Familie geliehene Spiele mitzählen (3.5.6) |
| `shops_wishes` | an | Spiele aus anderen Läden – Mit meiner Steam-Wunschliste vergleichen. Nimmt die Wunschliste, wie dieses Programm sie zuletzt gelesen hat. Steam wird dafür nicht gefragt. (3.5.6) |
| `shops_apart` | `[]` | Spiele aus anderen Läden – Diese Spiele nie vergleichen. Namen mit Komma dazwischen, für Spiele, die nur zufällig gleich heißen. Ein Rechtsklick in der Liste macht dasselbe. (3.5.6) |
| `shops_desktop` | an | Spiele aus anderen Läden – Meldung auf diesem PC (3.5.6) |
| `shops_phone` | an | Spiele aus anderen Läden – Meldung auf dem Handy (3.5.6) |
| `comp_on` | an | Programme zu deinen Spielen – Programme von allein starten und schließen. Aus: Es startet nichts mehr. Was gerade offen ist, wird nach dem Spiel noch geschlossen. (3.5.8) |
| `comp_linger` | 15 | Programme zu deinen Spielen – Nach dem Spiel warten (Sekunden) [0–600]. Stürzt ein Spiel ab oder startet in dieser Zeit neu, bleiben die Programme offen. (3.5.8) |
| `comp_grace` | 10 | Programme zu deinen Spielen – Zeit zum Schließen (Sekunden) [1–120]. Danach gilt es als nicht geschlossen. Erzwungen wird nur, wo du es beim Programm so gewählt hast. (3.5.8) |
| `comp_keep` | 100 | Programme zu deinen Spielen – Einträge im Verlauf (0 = keine) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programme zu deinen Spielen – Melden: `none` = Nie / `trouble` = Nur wenn etwas nicht klappt / `all` = Bei jedem Start und Ende (3.5.8) |
| `comp_never` | `[]` | Programme zu deinen Spielen – Spiele, die nie ein Programm starten (AppIDs, mit Komma getrennt) (3.5.8) |
| `comp_desktop` | an | Programme zu deinen Spielen – Meldung auf diesem PC (3.5.8) |
| `comp_phone` | aus | Programme zu deinen Spielen – Meldung auf dem Handy (3.5.8) |
| `mods_on` | an | Workshop-Mods – Meine Mods beobachten. Eine Anfrage an Steam je 100 Mods, ohne Schlüssel und ohne Anmeldung. (3.5.9) |
| `mods_hours` | 12 | Workshop-Mods – Alle … Stunden nachsehen [1–336] (3.5.9) |
| `mods_fresh` | 14 | Workshop-Mods – Gilt … Tage lang als frisch aktualisiert [1–365] (3.5.9) |
| `mods_sure` | 6 | Workshop-Mods – Verschwundene Mod erst nach … Stunden melden [0–72]. Bis dahin muss ein zweiter Blick dasselbe sagen. Manche Autoren verstecken eine Mod nur kurz, während sie daran basteln. (3.5.9) |
| `mods_skip` | `[]` | Workshop-Mods – Mods dieser Spiele weglassen. Zahlen mit Kommas, zum Beispiel 620, 440. Die AppID steht in der Adresse der Shopseite. (3.5.9) |
| `mods_copy` | aus | Workshop-Mods – Neue und geänderte Mods von selbst kopieren. Braucht noch einmal so viel Platz wie die Mods selbst. Wie viel das ist, steht in der Liste. (3.5.9) |
| `mods_dir` | `` | Workshop-Mods – Ordner für die Kopien. Leer = „Steam-Workshop“ in deinen Dokumenten. Darin ein Ordner je Spiel, und darin einer je Mod. (3.5.9) |
| `mods_scope` | `all` | Workshop-Mods – Mods welcher Spiele kopieren: `all` = Alle Spiele mit Mods / `only` = Nur die in der Liste / `except` = Alle außer denen in der Liste (3.5.9) |
| `mods_games` | `[]` | Workshop-Mods – Liste der Spiele (AppIDs). Zahlen mit Kommas, zum Beispiel 620, 440. Die AppID steht in der Adresse der Shopseite. (3.5.9) |
| `mods_gone_only` | aus | Workshop-Mods – Nur Mods kopieren, die verschwunden sind. Spart viel Platz, aber Steam kann schneller sein und die Dateien löschen, bevor das Programm es merkt. (3.5.9) |
| `mods_hidden` | aus | Workshop-Mods – Auch Mods ausgeblendeter Spiele kopieren. Ihr Name stünde dann für jeden sichtbar auf einem Ordner. (3.5.9) |
| `mods_keep` | 1 | Workshop-Mods – Ältere Fassungen je Mod aufheben [0–20]. Sie liegen im Ordner „_old“ des Spiels: der Weg zurück, wenn ein Update deinen Spielstand zerlegt. 0 = die neue Fassung ersetzt die alte. (3.5.9) |
| `mods_item_mb` | 5000 | Workshop-Mods – Mods über … MB weglassen [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Workshop-Mods – Mindestens … MB auf dem Laufwerk frei lassen (0 = nicht prüfen) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Workshop-Mods – Reihenfolge der Liste: `state` = Was Aufmerksamkeit braucht zuerst / `changed` = Zuletzt Geändertes zuerst / `name` = Nach Name / `game` = Nach Spiel / `size` = Größte zuerst (3.5.9) |
| `mods_tell` | `none` | Workshop-Mods – Meldungen über Mods: `none` = Nie / `gone` = Nur wenn eine verschwunden ist / `update` = Nur bei Updates / `both` = Bei beidem (3.5.9) |
| `mods_desktop` | an | Workshop-Mods – Meldung auf diesem PC (3.5.9) |
| `mods_phone` | an | Workshop-Mods – Meldung auf dem Handy (3.5.9) |
| `dl_on` | an | Steam-Downloads – Steams Downloads im Blick behalten. Liest, was Steam auf diesem PC ohnehin aufschreibt, und führt eine Liste über alles Fertige. Steam wird dafür online nichts gefragt. (3.4.6) |
| `dl_yield` | aus | Steam-Downloads – Idlen macht Platz für Downloads. Nur wenn Steam einen Download zurückhält, weil geidlet wird. Spielzeit, Achievements und Sammelkarten pausieren, bis alles geladen ist, und machen dann von selbst weiter. Wenn du Downloads beim Spielen in Steam erlaubst, brauchst du das nicht. (3.4.6) |
| `dl_power` | `wait` | Steam-Downloads – Downloads und PC-Schlaf: `off` = Haben nichts miteinander zu tun / `wait` = Der PC bleibt wach, bis alles geladen ist (empfohlen) / `alone` = … und auch Downloads allein dürfen ihn danach ausschalten. Was am Ende passiert, bestimmst du unter „PC-Schlaf“; solange dort nichts gewählt ist, bleibt der PC nur wach. Downloads, die du angehalten hast oder die Steam für später geplant hat, zählen nicht. (3.4.6) |
| `dl_tell` | `none` | Steam-Downloads – Melden, wenn etwas fertig ist: `none` = Nie / `each` = Jedes Spiel / `all` = Einmal, wenn alles da ist (3.4.6) |
| `dl_held` | aus | Steam-Downloads – Melden, wenn Steam einen Download zurückhält (3.4.6) |
| `dl_unit` | `bytes` | Steam-Downloads – Tempo anzeigen in: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steam-Downloads – Reagieren, wenn seit … Minuten zurückgehalten [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steam-Downloads – Höchstens … Minuten Platz machen [5–1440]. Danach geht das Idlen weiter und macht erst für einen anderen Download wieder Platz. Lädt trotz Platzmachen nichts, geht es nach 15 Minuten weiter. (3.4.6) |
| `dl_yield_from` | 0 | Steam-Downloads – Platz machen nur ab … Uhr [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steam-Downloads – … bis … Uhr [0–23]. Zweimal dieselbe Stunde heißt: den ganzen Tag. (3.4.6) |
| `dl_every` | 15 | Steam-Downloads – Solange etwas offen ist: alle … Sekunden nachsehen [5–600] (3.4.6) |
| `dl_calm` | 60 | Steam-Downloads – Sonst: alle … Sekunden nachsehen [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steam-Downloads – Erst ab … MB melden [0–1000000] (3.4.6) |
| `dl_tools` | aus | Steam-Downloads – Steams eigene Werkzeuge mitzählen (Proton, Redistributables) (3.4.6) |
| `dl_never` | `[]` | Steam-Downloads – Diese Spiele ignorieren. AppIDs, durch Kommas getrennt. Werden weder gezeigt noch gemeldet, und das Idlen macht für sie keinen Platz. (3.4.6) |
| `dl_keep` | 365 | Steam-Downloads – Liste … Tage behalten (0 = für immer) [0–3650] (3.4.6) |
| `dl_desktop` | an | Steam-Downloads – Meldung auf diesem PC (3.4.6) |
| `dl_phone` | an | Steam-Downloads – Meldung auf dem Handy (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | Spielstände (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Auch deren Spielstände suchen (empfohlen) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Spiele, die du selbst in Steam eingetragen hast (2.5.5) |
| `savegame_nonsteam_hidden` | true | Auch die in Steam ausgeblendeten (2.5.5) |
| `savegame_nonsteam_unknown` | true | Auch zeigen, wenn kein Speicherort bekannt ist (2.5.5) |
| `savegame_nonsteam_match` | folder | In der Datenbank finden (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Auch Orte prüfen, die nur für die Steam-Fassung gelten (2.5.5) |
| `savegame_nonsteam_folders` | [] | Ordner mit anderen Spielen (mit ; getrennt) (2.5.5) |
| `savegame_own_games` | [] | Eigene Spiele (2.5.5) |
| `savegame_registry_machine` | true | Auch Schlüssel für alle Nutzer des PCs (Zurückholen braucht Administratorrechte) (2.5.5) |
| `savegame_registry_mode` | merge | Beim Zurückholen (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Sicherheitsbremse – höchstens KB pro Spiel (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | Savegame-Editor (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Spielstände (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Spielstände im Klartext, Cheat-Menü und Mods (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | Sammlungen aufräumen |
| `collections_auto_rules` | [] | eigene Auto-Regeln für Sammlungen (1.5.3) |
| `collections_min_size` | 2 | kleinste Sammlung der eingebauten Regeln (1.5.3) |
| `store_search_facts_limit` | 200 | Spiele, die ein Klick auf „Durchspielzeiten und ProtonDB laden“ in der Store-Suche abfragt (1.9.0) |
| `proton_cache_days` | 30 | Tage, bis ProtonDB erneut nach einem Spiel gefragt wird (1.9.0) |
| `proton_pause_ms` | 300 | Pause zwischen zwei Fragen an ProtonDB in Millisekunden (1.9.0) |
| `bundles_auto` | an | Automatisch aktualisieren, wenn die Liste zu alt ist (2.1.1) |
| `bundles_cache_hours` | 24 | Zu alt nach (Stunden) (2.1.1) |
| `bundles_full_days` | 14 | Alle Nummern neu durchgehen nach (Tagen) (2.1.1) |
| `bundles_pause_ms` | 500 | Pause zwischen zwei Fragen (ms) (2.1.1) |
| `bundles_limit` | 5000 | Höchstens so viele Zeilen (0 = alle, empfohlen 5000) (2.1.1) |
| `bundles_double` | store | Doppelklick (2.1.1) |
| `cart_max_items` | 50 | Höchstens pro Klick (2.1.1) |
| `cart_batch` | 10 | Zusammen geschickt (2.1.1) |
| `cart_pause_ms` | 1000 | Pause zwischen zwei Portionen (ms) (2.1.1) |
| `cart_confirm` | an | Vorher die Liste mit den heutigen Preisen zeigen (2.1.1) |
| `cart_warn_total` | 50 | Noch einmal fragen ab (€, 0 = nie) (2.1.1) |
| `cart_unmark` | an | Danach die Markierungen entfernen (2.1.1) |
| `cart_open` | browser | Danach (2.1.1) |
| `pkgs_on` | off | Gesamten Paket-Katalog cachen (2.1.9) |
| `pkgs_scope` | hidden | Umfang (2.1.9) |
| `pkgs_stream` | an | Geänderte Pakete aus Steams Datenstrom auffrischen (2.1.9) |
| `pkgs_minutes` | 5 | In den Datenstrom schauen alle (Minuten) (2.1.9) |
| `pkgs_full_days` | 30 | Alles neu durchgehen nach (Tagen) (2.1.9) |
| `pkgs_recent` | 100000 | Neueste Paketnummern im kurzen Durchlauf (2.1.9) |
| `pkgs_pause_ms` | 500 | Pause zwischen zwei Fragen (ms) (2.1.9) |
| `pkgs_single` | off | Auch Pakete mit nur einem Spiel in der Paketsuche zeigen (2.1.9) |
| `mkt_on` | off | Den ganzen Steam-Markt im Cache halten (2.3.8) |
| `mkt_scope` | all | Was geladen wird (2.3.8) |
| `mkt_auto` | on | Automatisch aktualisieren (2.3.8) |
| `mkt_days` | 7 | Aktualisieren alle (Tage) (2.3.8) |
| `mkt_pause` | 5 | Pause zwischen zwei Fragen (Sekunden) (2.3.8) |
| `mkt_rest_minutes` | 5 | Pause nach „zu viele Anfragen“ (Minuten, verdoppelt sich jedes Mal) (2.3.8) |
| `mkt_only` | "" | Nur diese Spiele (AppIDs) (2.3.8) |
| `mkt_skip` | "" | Diese Spiele auslassen (AppIDs) (2.3.8) |
| `mkt_points` | 60 | Frühere Preise je Gegenstand behalten (2.3.8) |
| `mkt_results` | 1000 | Höchstens so viele Treffer zeigen (2.3.8) |
| `mkt_convert` | on | Preise in meine Währung umrechnen (2.3.8) |
| `mh_on` | off | Preisverlauf aller Gegenstände laden (2.4.4) |
| `mh_scope` | all | Was geladen wird (2.4.4) |
| `mh_own_first` | on | Meine eigenen Gegenstände vor allem anderen (2.4.4) |
| `mh_order` | offers | Was zuerst kommt (2.4.4) |
| `mh_days` | 0 | Steam erneut nach einem Verlauf fragen (2.4.4) |
| `mh_keep_days` | 0 | Wie viel Verlauf behalten (2.4.4) |
| `mh_min_offers` | 0 | Nur Gegenstände mit mindestens so vielen Angeboten (2.4.4) |
| `mh_min_price` | 0.0 | Nur Gegenstände ab diesem Preis (US-Dollar) (2.4.4) |
| `mh_only` | "" | Nur diese Spiele (AppIDs) (2.4.4) |
| `mh_skip` | "" | Diese Spiele auslassen (AppIDs) (2.4.4) |
| `mh_pause` | 8 | Pause zwischen zwei Fragen (Sekunden) (2.4.4) |
| `mh_adapt` | on | Nach „zu viele Anfragen“ von selbst langsamer fragen (2.4.4) |
| `mh_rest_minutes` | 5 | Pause nach „zu viele Anfragen“ (Minuten, verdoppelt sich jedes Mal) (2.4.4) |
| `mh_cap_gb` | 10 | Diese Datei darf höchstens so groß werden (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | So viel bleibt auf dem Laufwerk immer frei (GB) (2.4.4) |
| `swap_need` | missing | Karten tauschen – Du bekommst (2.6.5) |
| `swap_fair` | missing | Karten tauschen – Die andere Person bekommt (2.6.5) |
| `swap_keep` | 1 | Karten tauschen – So viele Stück jeder Karte behältst du (2.6.5) |
| `swap_max` | 20 | Karten tauschen – Höchstens so viele Tausche je Angebot (0 = alle) (2.6.5) |
| `swap_foil` | on | Karten tauschen – Auch Glanzkarten tauschen (nur gegen Glanzkarten) (2.6.5) |
| `swap_skip_full` | on | Karten tauschen – Abzeichen auslassen, die schon auf der höchsten Stufe sind (2.6.5) |
| `swap_keep_theirs` | 1 | Karten tauschen – So viele Stück jeder Karte behält die andere Person (2.6.5) |
| `swap_max_loss` | 0.0 | Karten tauschen – Deine Karte darf höchstens so viel mehr wert sein (0 = egal) (2.6.5) |
| `swap_skip_games` | – | Karten tauschen – Diese Spiele auslassen (AppIDs) (2.6.5) |
| `swap_remember_days` | 3 | Karten tauschen – Karten eines geöffneten Angebots so viele Tage zurücklegen (0 = nein) (2.6.5) |
| `swap_most` | 50 | Karten tauschen – Höchstens so viele Personen je Suche (0 = alle) (2.6.5) |
| `swap_pause` | 8 | Karten tauschen – Pause zwischen zwei Fragen (Sekunden) (2.6.5) |
| `swap_login` | off | Karten tauschen – Mit deiner Anmeldung lesen (zeigt auch Inventare nur für Freunde) (2.6.5) |
| `swap_fill` | on | Karten tauschen – Karten im Link zur Tauschseite nennen (2.6.5) |
| `swap_only` | off | Karten tauschen – Nur Personen mit passenden Tauschen zeigen (2.6.5) |
| `swap_hours` | 12 | Karten tauschen – Karten von Freunden gelten so viele Stunden als aktuell (2.6.5) |
| `swap_people` | [] | Karten tauschen – Person hinzufügen (2.6.5) |
| `swap_hidden` | [] | Karten tauschen – Diese Person nie fragen (2.6.5) |
| `buy_goal` | `set` | Fehlende Karten kaufen – Ziel: `set` = jedes Set einmal fertig machen / `level` = bis zum gewählten Abzeichen-Level (4.0.1) |
| `buy_level` | 5 | Fehlende Karten kaufen – Karten sammeln bis zu diesem Abzeichen-Level [1–5] (3.2.7) |
| `buy_foil` | aus | Fehlende Karten kaufen – Auch Glanzabzeichen (teuer) (3.2.7) |
| `buy_min_have` | 1 | Fehlende Karten kaufen – Nur Sets mit mindestens so vielen verschiedenen Karten (0 = auch nie begonnene) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Fehlende Karten kaufen – Nur Sets, die mindestens zu so viel Prozent voll sind [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Fehlende Karten kaufen – Nur Spiele mit mindestens so vielen Stunden [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Fehlende Karten kaufen – So viele Sets auf einmal (0 = alle) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Fehlende Karten kaufen – Welche Sets zuerst kommen: `fewest` = wenigste fehlende Karten / `cheap` = günstigste / `played` = am meisten gespielt zuerst / `name` = nach Name (3.2.7) |
| `buy_max_card` | 0 | Fehlende Karten kaufen – Sets auslassen, in denen eine Karte mehr kostet als (0 = egal) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Fehlende Karten kaufen – Sets auslassen, die insgesamt mehr kosten als (0 = egal) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Fehlende Karten kaufen – Auf einmal nicht mehr ausgeben als (0 = egal) [0–100000] (3.2.7) |
| `buy_skip_drops` | aus | Fehlende Karten kaufen – Spiele auslassen, die noch gratis Karten abwerfen (3.2.7) |
| `buy_skip_games` | – | Fehlende Karten kaufen – Diese Spiele auslassen (AppIDs) (3.2.7) |
| `buy_again_days` | 1 | Fehlende Karten kaufen – Ein bei Steam geöffnetes Set so viele Tage nicht wieder vorschlagen [0–60] (3.2.7) |
| `buy_per_page` | 15 | Fehlende Karten kaufen – Verschiedene Karten auf einer Steam-Seite [1–100] (3.2.7) |
| `buy_open` | an | Fehlende Karten kaufen – Beim Öffnen der Seite einlesen, was zu alt ist (3.2.7) |
| `buy_pause` | 3 | Fehlende Karten kaufen – Pause zwischen zwei Fragen (Sekunden) [1–60] (3.2.7) |
| `buy_hours` | 6 | Fehlende Karten kaufen – Karten und Preise gelten so viele Stunden als aktuell [1–720] (3.2.7) |
| `buy_all` | an | Fehlende Karten kaufen – Preise aller passenden Sets nach und nach im Hintergrund einlesen (3.9.8) |
| `buy_all_pause` | 8 | Fehlende Karten kaufen – Pause zwischen zwei Fragen im Hintergrund (Sekunden) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Fehlende Karten kaufen – Preise im Hintergrund nach so vielen Tagen neu einlesen [1–90] (3.9.8) |
| `fc_by` | `total` | Mit Freunden vergleichen – Die Plätze zählen: `total` = alle Stunden / `recent` = die letzten zwei Wochen (3.1.2) |
| `fc_view` | `friends` | Mit Freunden vergleichen – Zuerst zeigen: `friends` = Freunde / `together` = Ein Freund / `games` = Spiel für Spiel (3.1.2) |
| `fc_open` | an | Mit Freunden vergleichen – Beim Öffnen der Seite einlesen, was zu alt ist (3.1.2) |
| `fc_free` | an | Mit Freunden vergleichen – Gespielte Gratis-Spiele mitzählen (3.1.2) |
| `fc_private` | an | Mit Freunden vergleichen – Auch Freunde ohne sichtbare Stunden zeigen (3.1.2) |
| `fc_played` | aus | Mit Freunden vergleichen – Nur Spiele, die beide gespielt haben (3.1.2) |
| `fc_min_hours` | 0 | Mit Freunden vergleichen – Spiele: erst ab so vielen Stunden (0 = alle) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Mit Freunden vergleichen – Diese Spiele auslassen (AppIDs) (3.1.2) |
| `fc_most` | 0 | Mit Freunden vergleichen – Höchstens so viele Freunde auf einmal (0 = alle) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Mit Freunden vergleichen – Pause zwischen zwei Fragen (Sekunden) [0–60] (3.1.2) |
| `fc_hours` | 24 | Mit Freunden vergleichen – Stunden von Freunden gelten so viele Stunden als aktuell [1–720] (3.1.2) |
| `fc_hidden` | [] | Mit Freunden vergleichen – Diese Person nie fragen (3.1.2) |
| `ng_kind` | `any` | Spieleabend – Was es kann: `any` = Alle Mehrspieler-Spiele / `online` = Online / `coop` = Zusammen (Koop) / `versus` = Gegeneinander / `couch` = Auf einem Sofa / `lan` = Im lokalen Netzwerk (3.6.7) |
| `ng_show` | `any` | Spieleabend – Wer es hat: `any` = Alles, was geht / `all` = Alle haben es / `share` = Ein Exemplar reicht / `buy` = Jemandem fehlt es (3.6.7) |
| `ng_sort` | `played` | Spieleabend – Reihenfolge: `played` = Meiste gemeinsame Stunden / `fresh` = Kaum Gespieltes zuerst / `liked` = Beste Bewertungen zuerst / `name` = Nach Name / `price` = Günstigstes zuerst (3.6.7) |
| `ng_played` | `any` | Spieleabend – Bisher gespielt: `any` = Neu und bekannt / `new` = Neu für alle / `known` = Alle kennen es (3.6.7) |
| `ng_missing` | 1 | Spieleabend – Kauf vorschlagen, wenn das Spiel höchstens so vielen fehlt (0 = nie) [0–10] (3.6.7) |
| `ng_price` | 0 | Spieleabend – Kauf vorschlagen bis zu diesem Preis pro Person (0 = egal) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Spieleabend – Bewertungen: mindestens so viel Prozent positiv (0 = egal) [0–100] (3.6.7) |
| `ng_share` | an | Spieleabend – Spiele mit Remote Play Together mitzählen, bei denen ein Exemplar reicht (3.6.7) |
| `ng_free` | an | Spieleabend – Gratis-Spiele zeigen, die sich jemand noch holen muss (3.6.7) |
| `ng_most` | 2000 | Spieleabend – Den Shop nach höchstens so vielen Spielen fragen [100–20000] (3.6.7) |
| `ng_open` | an | Spieleabend – Fehlendes einlesen, sobald sich die Gruppe ändert (3.6.7) |
| `ng_names` | an | Spieleabend – Im kopierten Text sagen, wem ein Spiel fehlt (3.6.7) |
| `ng_skip` | – | Spieleabend – Diese Spiele auslassen (AppIDs) (3.6.7) |
| `ng_hours` | 24 | Spieleabend – Angaben aus dem Shop gelten so viele Stunden [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Achievements vergleichen – Die Plätze zählen: `unlocked` = freigeschaltete Achievements / `perfect` = Spiele mit 100 % / `average` = durchschnittlicher Fortschritt (3.2.6) |
| `fa_view` | `friends` | Achievements vergleichen – Zuerst zeigen: `friends` = Freunde / `together` = Ein Freund / `games` = Spiel für Spiel (3.2.6) |
| `fa_show` | `all` | Achievements vergleichen – Bei einem Freund zeigen: `all` = alle Spiele / `theirs` = dein Freund hat mehr / `mine` = du hast mehr (3.2.6) |
| `fa_open` | an | Achievements vergleichen – Beim Öffnen der Seite einlesen, was zu alt ist (3.2.6) |
| `fa_secret` | aus | Achievements vergleichen – Text versteckter Achievements zeigen (3.2.6) |
| `fa_started` | aus | Achievements vergleichen – Nur Spiele, die beide begonnen haben (3.2.6) |
| `fa_min_total` | 0 | Achievements vergleichen – Spiele: erst ab so vielen Achievements (0 = alle) [0–5000] (3.2.6) |
| `fa_unplayed` | aus | Achievements vergleichen – Auch nach Spielen ohne Spielzeit fragen (mehr Anfragen an Steam) (3.2.6) |
| `fa_most` | 0 | Achievements vergleichen – Höchstens so viele Freunde auf einmal (0 = alle) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Achievements vergleichen – Pause zwischen zwei Fragen (Sekunden) [0–60] (3.2.6) |
| `fa_single` | 50 | Achievements vergleichen – Falls Steam nur Spiel für Spiel antwortet: höchstens nach so vielen Spielen je Freund fragen (0 = gar nicht) [0–500] (3.2.6) |
| `fa_hours` | 72 | Achievements vergleichen – Achievements von Freunden gelten so viele Stunden als aktuell [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Selbstzerstörungsmodus – Sicherheits-Timer (Sekunden, mindestens 120) (2.6.6) |
| `boom_what` | `idle` | Selbstzerstörungsmodus – Art der Selbstzerstörung. „In echt“ heißt: Steam startet das Spiel, als hättest du auf Spielen geklickt. Programme, Werkzeuge und Spiele, die noch ein Update brauchen, bleiben draußen, ebenso alles, was die Schutzregeln aussperren. Spiele, die über einen anderen Launcher laufen, musst du eventuell selbst schließen. `idle` = Die ganze Bibliothek im Idle / `real` = Alle installierten Spiele in echt / `both` = Beides: Installierte in echt, der Rest im Idle (3.0.2) |
| `boom_phone` | off | Selbstzerstörungsmodus – Handys dürfen diesen Modus starten. Aus (empfohlen): Kein Handy kann ihn starten, auch kein Admin-Handy. Stoppen geht immer. Diesen Schalter kann man nur hier am PC ändern. (3.0.2) |
| `boom_real_pause` | 5.0 | Selbstzerstörungsmodus – Echte Spiele: Pause zwischen zwei (Sekunden) (3.0.2) |
| `boom_real_max` | 0 | Selbstzerstörungsmodus – Echte Spiele: höchstens (0 = alle) (3.0.2) |
| `boom_real_grace` | 10 | Selbstzerstörungsmodus – Echte Spiele: Zeit zum freiwilligen Schließen (Sekunden) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Selbstzerstörungsmodus – Was startet (2.6.6) |
| `boom_excluded` | off | Selbstzerstörungsmodus – Auch ausgeschlossene Spiele starten (2.6.6) |
| `boom_wave` | 10 | Selbstzerstörungsmodus – Spiele je Welle (2.6.6) |
| `boom_wave_pause` | 1.0 | Selbstzerstörungsmodus – Pause zwischen zwei Wellen (Sekunden) (2.6.6) |
| `boom_minutes` | 0 | Selbstzerstörungsmodus – Beenden nach (Minuten, 0 = bis ich stoppe) (2.6.6) |
| `boom_min_free_mb` | 0 | Selbstzerstörungsmodus – Notbremse: beenden unter (MB freier Arbeitsspeicher, 0 = aus) (2.6.6) |
| `boom_low_priority` | on | Selbstzerstörungsmodus – Prozessor zuerst Windows und dem Protokoll überlassen (2.6.6) |
| `boom_resume` | on | Selbstzerstörungsmodus – Danach mit dem weitermachen, was vorher lief (2.6.6) |
| `boom_backup` | on | Selbstzerstörungsmodus – Einstellungen und Datenbanken vor dem Start sichern (2.6.6) |
| `boom_beat_seconds` | 1.0 | Selbstzerstörungsmodus – Crash-Protokoll: Zustand notieren alle (Sekunden) (2.6.6) |
| `boom_keep_logs` | 10 | Selbstzerstörungsmodus – So viele Crash-Protokolle behalten (2.6.6) |
| `mw_on` | on | Preisalarm – Preise der Merkliste prüfen (empfohlen) (2.6.1) |
| `mw_minutes` | 30 | Preisalarm – Prüfen alle … Minuten (2.6.1) |
| `mw_desktop` | on | Preisalarm – Meldung auf diesem PC (2.6.1) |
| `mw_phone` | on | Preisalarm – Meldung auf dem Handy (2.6.1) |
| `mw_quiet` | off | Preisalarm – Ruhezeit: In dieser Zeit kommt kein Alarm (2.6.1) |
| `mw_quiet_from` | 22 | Preisalarm – Ruhe ab (Uhr) (2.6.1) |
| `mw_quiet_to` | 8 | Preisalarm – Ruhe bis (Uhr) (2.6.1) |
| `mw_quiet_do` | later | Preisalarm – Alarme aus der Ruhezeit (2.6.1) |
| `mw_new_drop` | 10 | Preisalarm – Melden, wenn er um … % fällt (0 = nein) (2.6.1) |
| `mw_new_rise` | 0 | Preisalarm – Melden, wenn er um … % steigt (0 = nein) (2.6.1) |
| `mw_new_days` | 7 | Preisalarm – Die Änderung zählt innerhalb von (2.6.1) |
| `mw_new_once` | off | Preisalarm – Nur einmal melden, dann ausschalten (2.6.1) |
| `mw_source` | lowest | Preisalarm – Welcher Preis zählt (2.6.1) |
| `mw_confirm` | 1 | Preisalarm – Erst nach so vielen Prüfungen hintereinander melden (2.6.1) |
| `mw_rearm` | 3 | Preisalarm – Wieder scharf, sobald der Preis um … % zurückgegangen ist (2.6.1) |
| `mw_more` | 10 | Preisalarm – Noch einmal melden, wenn sich der Preis um weitere … % bewegt (0 = nein) (2.6.1) |
| `mw_repeat_hours` | 0 | Preisalarm – Alle … Stunden erinnern, solange es so bleibt (0 = nein) (2.6.1) |
| `mw_min_sold` | 0 | Preisalarm – Nur melden, wenn in 24 Stunden mindestens so viele verkauft wurden (2.6.1) |
| `mw_pause` | 8 | Preisalarm – Pause zwischen zwei Fragen (Sekunden) (2.6.1) |
| `mw_adapt` | on | Preisalarm – Nach „zu viele Anfragen“ von selbst langsamer fragen (2.6.1) |
| `mw_rest_minutes` | 5 | Preisalarm – Pause nach „zu viele Anfragen“ (Minuten, verdoppelt sich jedes Mal) (2.6.1) |
| `mw_log_most` | 200 | Preisalarm – So viele bisherige Alarme aufheben (2.6.1) |
| `cleanup_steam_leftovers` | an | Steam-Reste |

## Handy-Fernbedienung
| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `remote_enabled` | aus | an/aus |
| `remote_port` | 8765 | Port |
| `remote_address` (2.2.3) | – | Adresse im QR-Code; leer = die erste (Heimnetz) |
| `remote_tls` | an | Verschlüsselung |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | Zertifikat erneuern |
| `remote_relay` (2.1.6) | off | Zu Hause und unterwegs |
| `remote_relay_url` | – | Adresse des Postfachs |
| `remote_relay_access` / `remote_relay_key` | – | Die beiden Schlüssel des Postfachs, verschlüsselt gespeichert |
| `remote_relay_actions` | on | Auch unterwegs steuern (aus: nur schauen) |
| `remote_relay_login` | on | Steam-Anmeldung auch unterwegs |
| `remote_relay_log` | on | Protokoll auch unterwegs zeigen |
| `remote_phones` (2.5.7) | – | Die gekoppelten Handys mit Schlüsseln und Rechten, verschlüsselt gespeichert |
| `remote_new_role` | `control` | Rechte neu gekoppelter Handys (`read`, `control`) |
| `remote_relay_admin` | an | Admin-Handys dürfen auch unterwegs Handys verwalten |
| `remote_control_login` | an | Handys mit „Steuern“ dürfen sich auch bei Steam anmelden |
| `remote_control_settings` (2.9.8) | an | Handys mit „Steuern“ dürfen die Einstellungen des Programms ändern. Seiten zu Zugriff, Anmeldungen und anderen Diensten brauchen immer ein Admin-Handy. |
| `remote_sync_phones` (3.1.5) | an | Gekoppelte Handys, die Einstellungen ändern dürfen, teilen die Einstellungen dieses PCs |
| `remote_friends` (3.2.1) | `all` | Handys dürfen den Freunde-Vergleich sehen: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Namen und Stunden deiner Freunde gehen dann von diesem PC ans Handy, immer über die verschlüsselte Leitung. Das Handy speichert nichts davon. |
| `remote_friend_achievements` (3.2.6) | `same` | Handys dürfen den Achievement-Vergleich sehen: `same` = Wie beim Stundenvergleich / `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Namen deiner Freunde und ihre Achievements gehen dann von diesem PC ans Handy, immer über die verschlüsselte Leitung. Steam zeigt beides ohnehin allen, und das Handy speichert nichts davon. |
| `remote_night` (3.6.7) | `same` | Handys dürfen den Spieleabend sehen: `same` = Wie beim Stundenvergleich / `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Namen deiner Freunde und welche Spiele sie haben gehen dann von diesem PC ans Handy, immer über die verschlüsselte Leitung. Steam zeigt beides ohnehin allen, und das Handy speichert nichts davon. |
| `remote_paid` (3.3.0) | `admin` | Welche Handys die bezahlten Preise sehen dürfen: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Was du gekauft hast und was es gekostet hat, geht dann von diesem PC an diese Handys, nur über die verschlüsselte Leitung. Zahlungsdaten werden weder gelesen noch gesendet. |
| `remote_wishes` (3.3.3) | `all` | Welche Handys die Wunschliste sehen dürfen: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Die Liste, ihre Preise und deine Wünsche gehen dann von diesem PC an diese Handys, nur über die verschlüsselte Leitung. Einen Wunsch ändern darf nur ein Handy, das steuern darf. |
| `remote_saves` (3.3.4) | `all` | Welche Handys die Spielstand-Sicherungen sehen dürfen: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. An diese Handys gehen nur die Namen der Spiele sowie Datum und Größe der Sicherungen, nie eine Datei. Ein Handy, das steuern darf, kann auch eine Sicherung starten. |
| `remote_level` (3.3.5) | `all` | Welche Handys das Steam-Level sehen dürfen: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. An diese Handys gehen dein Level, deine XP und die Abzeichen des billigsten Weges. Ein Handy, das steuern darf, kann den PC auch neu bei Steam nachsehen lassen. |
| `remote_steam_check` (3.3.7) | `all` | Handys dürfen den Steam-Check sehen: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Die Seite zeigt nur, welche Antworten wie erwartet sind, nie, was darin steht. |
| `remote_shots` (3.3.8) | `all` | Welche Handys sehen dürfen, wie viele Screenshots es gibt: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. An diese Handys gehen nur die Namen der Spiele, Anzahl, Datum und Größe. Ein Handy, das steuern darf, kann neue Bilder auch kopieren lassen. |
| `remote_shot_pics` (3.3.8) | `off` | Welche Handys kleine Vorschaubilder der Screenshots sehen dürfen: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Aus, bis du es einschaltest, denn auf Screenshots können Chats oder Namen zu sehen sein. Gesendet wird nur Steams kleine Vorschau, etwa 200 Pixel breit, über die verschlüsselte Leitung, und erst, wenn du in der App ein Spiel öffnest. Das Handy speichert sie nicht. |
| `remote_room` (3.4.0) | `all` | Wer die Laufwerke und installierten Spiele sieht: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Das Handy bekommt den kurzen Namen jedes Laufwerks, den freien Platz und je Spiel Name, Größe, eigene Stunden, letztes Spielen und Alter des Spielstand-Backups. Keine Ordner. Vom Handy aus lässt sich nichts deinstallieren. |
| `remote_diary` (3.4.1) | `all` | Wer das Spieltagebuch sieht: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Das Handy bekommt, wann du welches Spiel wie lange gespielt hast, und die echten Stunden deiner Bibliothek. Vom Handy aus lässt sich nichts ändern oder löschen. |
| `remote_trophies` (3.4.3) | `all` | Trophäenschrank auf Handys: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Das Handy bekommt die Namen deiner seltensten Achievements samt Spiel, die Punkte und die Summen. Ausgeblendete Spiele bleiben draußen. |
| `remote_pile` (3.4.4) | `all` | Wer den Stapel der Schande sieht: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Das Handy bekommt die Namen deiner Spiele mit ihrem Stand, deine eigenen Stunden, die Durchspielzeit und wann du zuletzt wirklich gespielt hast. Es kann auch den Stand eines Spiels setzen. |
| `remote_gone` (3.4.7) | `all` | Nicht mehr käufliche Spiele auf Handys: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Das Handy bekommt die Namen dieser Spiele, seit wann sie weg sind und deine Stunden darin, auf Wunsch auch die von deiner Wunschliste. Ausgeblendete Spiele bleiben draußen. |
| `remote_addons` (3.4.9) | `all` | DLCs deiner Spiele auf Handys: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Das Handy bekommt die Namen und Preise der fehlenden DLCs und wie viele DLCs du je Spiel hast. Ausgeblendete Spiele bleiben draußen. |
| `remote_launch` (3.5.0) | `control` | Startoptionen auf Handys: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Nur zum Lesen: Startoptionen können jedes Programm starten, deshalb ändert man sie nur am PC. Passwörter und Schlüssel darin sind geschwärzt, ausgeblendete Spiele bleiben draußen. |
| `remote_players` (3.5.2) | `all` | Spielerzahlen auf Handys: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Das Handy bekommt die Namen deiner Spiele, wie viele sie gerade spielen und deine eigenen Stunden. Ausgeblendete Spiele bleiben draußen. |
| `remote_cloud` (3.5.3) | `all` | Steam-Cloud auf Handys: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Handys sehen die Spiele mit Anzahl und Größe der Dateien, nie Dateinamen oder Inhalte. Die Kopien landen immer auf dem PC. Ausgeblendete Spiele bleiben draußen. |
| `remote_jotter` (3.5.5) | `control` | Merkzettel auf Handys: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Das Handy bekommt alles, was du geschrieben hast, dazu deine Noten, den Stand und deine Stunden, immer verschlüsselt. Es speichert nichts davon. Handys, die steuern dürfen, können auch schreiben. Ausgeblendete Spiele bleiben draußen. |
| `remote_shops` (3.5.6) | `all` | Spiele aus anderen Läden auf Handys: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Das Handy bekommt die Namen, die Läden, ob ein Spiel installiert ist, deine Stunden und den Treffer bei Steam. Ordner bekommt es nie. Ausgeblendete Spiele bleiben draußen. |
| `remote_companions` (3.5.8) | `control` | Programme zu Spielen auf Handys: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Das Handy sieht die Namen der Programme, ob sie offen sind und was zuletzt passiert ist, nie eine Datei oder einen Ordner. Handys, die steuern dürfen, können ein Programm an- und ausschalten. Hinzufügen oder starten können sie keins. |
| `remote_mods` (3.5.9) | `all` | Workshop-Mods auf Handys: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Handys sehen die Mods mit Stand und Größe, nie einen Ordner dieses PCs. Die Kopien landen immer auf dem PC. Ausgeblendete Spiele bleiben ausgeblendet. |
| `remote_downloads` (3.4.6) | `all` | Wer Steams Downloads sieht: `all` = Alle gekoppelten Handys / `control` = Nur Handys mit „Steuern“ oder „Admin“ / `admin` = Nur Admin-Handys / `off` = Kein Handy, nur dieser PC. Das Handy bekommt Namen und Größe von allem, was Steam lädt und geladen hat, das Tempo und ob das Idlen Platz macht. Keine Ordner. Ein Handy mit Steuerrecht kann das Idlen Platz machen oder weitergehen lassen. |
| `remote_read_log` | an | Handys mit „Nur lesen“ dürfen das Protokoll sehen |
| `remote_phone_note` | an | Meldung an diesem PC, wenn ein Handy gekoppelt wird |
| `remote_away_days` | 0 | Handys abmelden, die so viele Tage nicht da waren (0 = nie) |
| `remote_patch_show` (2.9.4) | an | Bei Android-Handys das Datum des Sicherheitsupdates anzeigen |
| `remote_patch_days` | 90 | Sicherheitsupdates markieren, die älter als so viele Tage sind (0 = nie) |
| `remote_relay_pair` (2.7.2) | an | Neue Handys über das Postfach koppeln |
| `remote_invite_minutes` | 10 | Koppeln von überall: Minuten, bis der QR-Code abläuft |
| `remote_invite_phones` | 1 | Koppeln von überall: Handys, die ein QR-Code hereinlässt |
| `chat_on` (2.5.8) | an | Messenger zwischen diesem PC und den Handys |
| `chat_between` | an | Handys dürfen untereinander schreiben |
| `chat_read_only` | an | Handys mit „Nur lesen“ dürfen schreiben |
| `chat_road` | an | Auch unterwegs, über dein Cloudflare-Postfach |
| `chat_receipts` | an | Den anderen zeigen, was ich gelesen habe |
| `chat_sound` | an | Ton bei neuen Nachrichten |
| `chat_secret` | aus | Neue Nachrichten verdecken (streng geheim) |
| `chat_enter` | an | Enter sendet, Umschalt + Enter macht eine neue Zeile |
| `chat_note` | `name` | Meldung bei neuen Nachrichten (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Neue Nachrichten zerstören sich nach dem Lesen (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Nachrichten auf diesem Gerät löschen nach (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Nicht abgeholte Nachrichten warten (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Neuer Briefschlüssel nach (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Gleiche Einstellungen auf allen Geräten: Aus dem Messenger geteilt (`note` = Meldung bei neuen Nachrichten, `receipts` = Den anderen zeigen, was ich gelesen habe, `secret` = Neue Nachrichten verdecken (streng geheim), `burn` = Neue Nachrichten zerstören sich nach dem Lesen, `keep` = Nachrichten auf diesem Gerät löschen nach, `keys` = Neuer Briefschlüssel nach, `groups` = Gruppen von jedem Gerät aus ändern) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Gleiche Einstellungen auf allen Geräten: Aus den übrigen Einstellungen geteilt (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | on | Ping-Verlauf speichern |
| `ping_keep_days` | 365 | Pings aufheben (Tage). 0 = für immer. Aufgehoben werden höchstens die neuesten 4.000 Messungen. |
| `nb_way` (2.9.6) | `calm` | Wann soll die Meldung kommen? `calm` = Gebündelt, sobald nichts Neues mehr dazukommt (empfohlen), `every` = Gebündelt, in festem Abstand, `daily` = Gebündelt, einmal am Tag, `each` = Sofort, jedes einzeln (viele Meldungen) |
| `nb_kinds` | `free, game` | Was gebündelt wird: `free` = Neue Gratis-Pakete hinzugefügt, `game` = Ein Spiel hat sein Ziel erreicht, `other` = Alles andere (Steam-Events, Preise, Internet-Ausfall …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Nichts Neues seit (Minuten) / Aber höchstens warten (Minuten) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Abstand (Minuten) / Um wie viel Uhr (0–23) |
| `nb_names` | 5 | So viele Pakete oder Spiele beim Namen nennen (0 = nur die Anzahl) |
| `nb_ver_way` (4.0.2) | `pace` | Neue Versionen dieses Programms: `pace` = Die erste sofort, die nächsten gesammelt (empfohlen), `daily` = Gebündelt, einmal am Tag, `each` = Sofort, jedes einzeln (viele Meldungen) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Nächste Meldung frühestens nach (Stunden) / Um wie viel Uhr (0–23) |
| `push_enabled` (1.8.8) | aus | Meldungen aufs Handy schicken |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Was gemeldet wird: `game` = Ein Spiel hat sein Ziel erreicht, `finished` = Alles fertig, `stopped` = Gestoppt, obwohl noch etwas übrig ist, `standby` = Wartet auf neue Spiele, `free` = Neue Gratis-Pakete hinzugefügt, `notice` = Steam-Events (Sales, Sticker, Termine), `offline` = Alarm: Der PC ist nicht mehr erreichbar, `started` = Etwas wurde gestartet |
| `push_topic` | – | Privater Kanal (geheim halten wie ein Passwort) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy-Server / Zugangstoken (freiwillig) |
| `push_offline_minutes` / `push_offline_running` | 30 / an | Offline-Alarm nach (Minuten) / Offline-Alarm nur, solange etwas läuft |
| `push_names` / `push_pc_name` | an / aus | Namen der Spiele nennen / Namen dieses PCs nennen |
| `push_collect_minutes` | 5 | Fertige Spiele sammeln (Minuten, 0 = sofort melden) |
| `push_priority` | 3 | Wichtigkeit (1 = ohne Ton, 5 = dringend) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | aus / 22 / 8 | Ruhezeit: kommt ohne Ton an / Ruhe ab (Uhr) / Ruhe bis (Uhr) |
| `push_alarm_loud` | aus | Der Offline-Alarm darf auch dann klingeln |
| `push_day_max` | 100 | Höchstens so viele Meldungen am Tag |
| `push_click` | an | Antippen einer Meldung öffnet unsere Handy-App |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | aus | Meldungen an Discord, Telegram und mehr – Meldungen hierhin schicken (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Was gemeldet wird: `game` = Ein Spiel hat sein Ziel erreicht, `finished` = Alles fertig, `stopped` = Gestoppt, obwohl noch etwas übrig ist, `standby` = Wartet auf neue Spiele, `free` = Neue Gratis-Pakete hinzugefügt, `event` = Steam-Events (Sales, Sticker, Termine), `check` = Stolperdraht: Spielzeit überwachen, `limit` = Alle Steam-Plätze sind belegt, `net` = Internet-Ausfall, `morning` = Guten-Morgen-Bericht, `price` = Preisalarm, `giveaway` = Gratis-Spiele anderer Läden, `release` = Erscheinungskalender, `news` = Neuigkeiten deiner Spiele, `power` = PC-Schlaf, `started` = Etwas wurde gestartet, `paid` = Bezahlte Preise (3.3.0), `cards` = Kartenwächter (3.3.1), `wish` = Wunschliste und Angebots-Alarm (3.3.3), `saves` = Spielstände automatisch sichern (3.3.4), `level` = Steam-Level (3.3.5), `steam` = Steam-Check (3.3.7), `shots` = Screenshots automatisch kopieren (3.3.8), `room` = Platz schaffen auf vollen Laufwerken (3.4.0), `diary` = Spieltagebuch (3.4.1), `trophy` = Trophäenschrank (3.4.3), `pile` = Stapel der Schande (3.4.4), `download` = Steam-Downloads (3.4.6), `gone` = Nicht mehr zu kaufen (3.4.7), `addon` = DLCs deiner Spiele (3.4.9), `players` = Spielerzahlen (3.5.2), `cloud` = Spielstände in der Steam-Cloud (3.5.3), `mods` = Workshop-Mods (3.5.9), `shops` = Spiele aus anderen Läden (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | an | Namen der Spiele nennen |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | aus | Immer ohne Ton ankommen |
| `out_discord_url` / `out_discord_card` | – / an | Discord: Webhook-URL (geheim halten) / Als farbige Karte statt als einfacher Text |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Token deines Bots / Nummer des Chats oder @Kanal / Thema einer Gruppe (Nummer, 0 = keins) |
| `out_home_way` | `panel` | Home Assistant: Kommt an als: `panel` = Hinweis in Home Assistant, `notify` = Nachricht an ein Gerät (notify), `event` = Ereignis für Automationen, `webhook` = Webhook (ohne Token) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Adresse von Home Assistant / Langlebiges Zugriffstoken / Dienst, zum Beispiel mobile_app_mein_handy / ID des Webhooks (geheim halten) |
| `out_web_url` / `out_web_token` | – | Eigene Adresse (Webhook): Adresse (https://…) / Zugangstoken (freiwillig, geht als Bearer mit) |
| `out_web_form` | `json` | Format: `json` = JSON mit allen Einzelheiten, `slack` = Slack (auch Mattermost, Rocket.Chat), `text` = Einfacher Text |
| `out_home_alive` / `out_web_alive` | 0 | Lebenszeichen alle (Minuten, 0 = keins) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | aus / 22 / 8 | Ruhezeit: kommt ohne Ton an / Ruhe ab (Uhr) / Ruhe bis (Uhr) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / aus / 200 | Fertige Spiele sammeln (Minuten, 0 = sofort melden) / Namen dieses PCs nennen / Höchstens so viele Meldungen am Tag |
| `phone_login` (2.0.3) | an | Steam-Anmeldung übers Handy: Anmelden übers Handy erlauben |
| `phone_login_keep` | an | Diese Anmeldung verschlüsselt merken und selbst erneuern |
| `phone_login_notify` | an | Dem Handy Bescheid geben, wenn eine Anmeldung nötig ist |
| `phone_login_screen` | an | QR-Code auf dem Bildschirm des PCs zeigen |
| `phone_login_warn` | an | Früh warnen, wenn sich die Anmeldung nicht mehr selbst erneuern kann |
| `phone_login_minutes` | 5 | Auf die Bestätigung warten (Minuten) (1–30) |
| `phone_login_name` | – | Name, den Steam für diesen PC zeigt (leer = automatisch) |
| `morning_enabled` (1.9.6) | an | Guten-Morgen-Bericht: Bericht schicken |
| `morning_hour` / `morning_minute` | 8 / 0 | Stunde (0–23) / Minute (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | An diesen Tagen |
| `morning_late_hours` | 6 | PC war aus: noch so viele Stunden später schicken (0 = nur pünktlich) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Was drinsteht: `hours` = Gespielte Stunden, `games` = Spiele mit den meisten Stunden, `free` = Neue Gratis-Spiele, `ach` = Neue Achievements, `errors` = Fehler, `now` = Was gerade läuft, `total` = Gesamte Spielzeit, `joke` = Ein Spruch zum Schluss |
| `morning_top` | 3 | Höchstens so viele Namen pro Zeile |
| `morning_skip_empty` | aus | Nichts schicken, wenn nichts passiert ist |
| `morning_phone` / `morning_desktop` | an / aus | Meldung aufs Handy / Meldung auf diesem PC |
| `morning_push_names` | aus | Spielnamen auch über den fremden Push-Server (ntfy) schicken |

## KI-Assistenten (MCP)
| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `ai_enabled` | aus | KI-Assistenten an/aus |
| `ai_control` | aus | Steuern erlauben (aus = nur lesen) |
| `ai_port` | 8766 | Port (nur 127.0.0.1) |
| `ai_key` | – | Schlüssel der Schnittstelle |
| `ai_blocked_tools` | `[]` | Was eine KI nutzen darf: Haken weg, und keine KI-App sieht es mehr. Alle an = empfohlen. |
| `ai_max_page` | 200 | Höchstens Einträge je Antwort (10–1000) |
| `ai_lock_tries` | 10 | Falsche Schlüssel bis zur Sperre (3–100) |
| `ai_lock_seconds` | 60 | Sperrzeit in Sekunden (10–3600) |
| `ai_plugin_link` | aus | Claude-Erweiterung/-Plugin findet Adresse und Schlüssel selbst (Datei nur für dein Benutzerkonto) |

## Browser-Erweiterung (2.7.8)

Zeigt auf den Steam-Seiten im Browser, wie weit ein Spiel hier ist: Stunden, Ziel, Achievements, läuft oder läuft nicht. Ein Klick startet oder stoppt es.

| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `browser_enabled` | aus | Browser-Erweiterung hereinlassen |
| `browser_control` | an | Die Erweiterung darf Spiele starten und stoppen. Aus: Sie schaut nur zu. Achievements freischalten kann sie nie, und ausgeschlossene Spiele bleiben ausgeschlossen. |
| `browser_port` | 8767 | Port (nur 127.0.0.1) |
| `browser_key` | – | Schlüssel der Schnittstelle |
| `browser_lock_tries` | 10 | Falsche Schlüssel bis zur Sperre (3–100) |
| `browser_lock_seconds` | 60 | Sperrzeit in Sekunden (10–3600) |

## Kommandozeile & Server-Modus (1.5.5)
| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `cli_enabled` | an | Dieses Fenster antwortet der Kommandozeile (empfohlen) |
| `cli_achievements` | an | Befehle dürfen das Freischalten von Achievements starten (jedes Mal nur mit --yes) |
| `server_start` | `playtime` | Der Server-Modus startet `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minuten, die beim Start auf Steam und die Anmeldung gewartet wird (0 = endlos) |
| `server_check_seconds` | 60 | Sekunden zwischen zwei Blicken, ob Steam noch da ist (0 = nie) |
| `server_status_minutes` | 30 | Minuten zwischen zwei Statuszeilen im Protokoll (0 = nie) |
| `server_exit_when_done` | aus | Server-Modus beenden, wenn nichts mehr zu tun ist |
| `server_remote` | an | Der Server-Modus bedient auch die Handy-Fernbedienung (wenn sie eingeschaltet ist) |
| `server_ai` | an | Der Server-Modus bedient auch KI-Assistenten (wenn sie eingeschaltet sind) |

## Caches
**Alles unter Einstellungen → „Cache & Steam-Katalog“:** Die Optionen für Inventar, Verlauf, Marktpreise, Spielepakete, ProtonDB, Durchspielzeit, Erfolgsquoten, Familie, Ranglisten, Pings und Bilder lagen verstreut auf anderen Seiten und in anderen Fenstern. Sie sind hierher umgezogen, nach Themen sortiert; alle deine Werte bleiben, wie sie waren. (2.4.3)

| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = nur Arbeitsspeicher, nach jedem Start neu aufgebaut (1.3.1) |
| `catalog_memory` | `auto` | wie viel vom Steam-Katalog im RAM liegt: `full` = alles, `part` = nur der aktive Teil, `auto` = je nach eingebautem RAM (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: ab so vielen GB liegt alles im RAM (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: Apps, deren volle Daten im RAM bleiben (500–400000) |
| `cache_refresh` | `{}` | Aktualisierungs-Regel pro Cache: `auto`, `never` oder alle N `minutes`/`hours`/`days`, sobald fertig; Untergrenze 60 Min. (Katalog, Profil-Prüfung, Free Packages) bzw. 15 Min. (1.3.1) |
| `catalog_prices` | `false` | aktuellen und historisch tiefsten Preis jeder kostenpflichtigen App im Katalog speichern, höchstens einmal am Tag (1.3.1) |
| `profile_scan_scope` | `catalog` | welche Spiele die Steam-Profil-Prüfung abdeckt: `library` = nur deine Bibliothek, `catalog` = erst deine Bibliothek, dann der Rest des Steam-Katalogs (empfohlen); ihre Antworten bleiben mindestens 7 Tage frisch, egal was `cache_refresh` sagt (1.4.6) |
| `profile_page_delay` | `2.0` | Sekunden zwischen zwei Store-Seiten der Steam-Profil-Prüfung, 1–60 (1.4.6) |

## Idle-Zeitpläne
| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `schedule_enabled` | `false` | Zeitpläne an/aus (1.3.8) |
| `schedule_rules` | `[]` | bis 50 Regeln: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = Montag), `start`/`end` (`HH:MM`, Ende vor Beginn = über Mitternacht, gleich = ganztags), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`JJJJ-MM-TT[ HH:MM]`), `max_parallel` (0 = unverändert) |
| `schedule_modes` | `{}` | pro Funktion: `outside` (`pause`, `stop`, `ignore`) und `auto_start` |
| `schedule_log` | `true` | jeden Wechsel ins Protokoll schreiben |
| `schedule_apply_parallel` | `true` | Regeln dürfen die Zahl gleichzeitiger Spiele senken |

## Protokoll
| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | Log ab dieser Größe teilen, 0 = nie |
| `log_keep_files` | 3 | alte Teile behalten, 0 = alle |

## Statistik- & Achievement-Editor (1.3.7)
| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `stats_editor_enabled` | `true` | Statistik-Editor anbieten (Rechtsklick → *Statistiken bearbeiten*) |
| `stats_confirm` | `always` | vor dem Speichern nachfragen: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | Min./Max. des Spiels einhalten |
| `stats_respect_increment_only` | `true` | „darf nur steigen“ einhalten (`false` = nur warnen) |
| `stats_respect_max_change` | `true` | vor größeren Sprüngen warnen, als das Spiel pro Speichern erlaubt |
| `stats_edit_protected` | `false` | geschützte Statistiken trotzdem ändern |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | geschützte Statistiken / Durchschnittswerte anzeigen |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | warnen ab einer Änderung um so viel Prozent / um diesen Betrag, 0 = nie |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | vor dem Speichern sichern / Sicherungen je Spiel, 0 = alle |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | *Alles zurücksetzen* zeigen / auch Achievements zurücksetzen |
| `stats_save_wait_seconds` | 5 | Sekunden warten, bis Steam gespeichert hat |
| `stats_float_decimals` | 2 | angezeigte Nachkommastellen |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | vor Freischalten/Sperren nachfragen / globale Prozente laden |
| `achv_default_filter` | `all` | Filter beim Öffnen: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | geschützte Achievements trotzdem ändern |
| `achv_allow_closed` | `false` | Auch Achievements fehlender DLCs und archivierte versuchen (2.5.9) |

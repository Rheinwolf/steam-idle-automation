# Registro delle modifiche

> 🌍 [English](../../../CHANGELOG.md) · Italiano

Le modifiche che riguardano entrambi i programmi sono elencate qui **una sola volta**, dalla più recente. I due registri dei programmi elencano solo ciò che è cambiato in quel programma.

Steam Idle Automation è composto da due programmi indipendenti, ciascuno con il proprio registro:

- 🐍 [Steam Idle Automation (Python/Tkinter)](CHANGELOG-Python.md)
- 🎯 [Steam Idle Automation (Flutter/Dart)](CHANGELOG-Flutter.md)

## [3.6.4] – 2026-12-20

### Modificato – Un unico registro delle modifiche comune
- Le modifiche che riguardano entrambi i programmi sono ora scritte **una sola volta** in `CHANGELOG.md` e in cima alle note di rilascio (*Novità in entrambi i programmi*). I registri di Python e Flutter elencano solo le proprie modifiche, altrimenti *Nessuna modifica propria*.

## [3.6.3] – 2026-12-20

### Aggiunto – Il catalogo indicizza tutto Steam, con una finestra di statistiche
- **Ogni app, ogni tipo:** il catalogo Steam ora elenca giochi, demo, DLC, mod, software, colonne sonore, video e hardware e conserva i dati del negozio di ciascuno – tipo, gratis o no, prezzo, sconto, pacchetto, gioco base, demo, obiettivi e carte collezionabili (`IStoreBrowseService/GetItems`, senza chiave, 200 app per richiesta). I dati più vecchi di un giorno vengono riletti; le demo trovate sulla pagina di un gioco vengono aggiunte al catalogo.
- **Obiettivi:** il numero di obiettivi e il controllo del profilo Steam vengono chiesti solo per le app che hanno davvero obiettivi, così il giro completo è molto più breve.
- **Free Packages** legge prima dal catalogo il gioco base e il controllo a pagamento/gratis e aggiunge alla lista i candidati gratuiti del catalogo che non possiedi ancora (0 € con pacchetto, free to play).
- **Statistiche del catalogo …:** una nuova finestra mostra quante app di ogni tipo ha Steam, quante sono gratis in questo momento, free to play, regalate (sconto 100 %) o scontate, quante hanno obiettivi e carte, quante ne possiedi e a che punto è il controllo del profilo.
- **Potenziale di obiettivi:** la scheda Obiettivi mostra anche quanti obiettivi avresti con ogni free package riscattato e ogni obiettivo sbloccato (*Potenziale …*: i tuoi obiettivi, i free package che non possiedi ancora, i loro obiettivi, il totale, quanto resta aperto e i free package con più obiettivi). Le app che possiedi già contano una volta sola.
- **Test:** +6 Python (`tests/test_catalog.py`, `tests/test_ach_potential.py`), +2 Flutter (`test/catalog_test.dart`, `test/ach_potential_test.dart`)

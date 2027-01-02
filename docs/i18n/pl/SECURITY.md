# Polityka bezpieczeństwa

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · **Polski** · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ To jest tłumaczenie. Wiążąca jest wersja angielska.

## Wspierane wersje
Poprawki bezpieczeństwa dostaje tylko **najnowsze wydanie**. Zaktualizuj przed zgłoszeniem – program na PC i aplikacja na telefon same szukają aktualizacji.

| Wersja | Wspierana |
|---|---|
| Najnowsze wydanie 3.x | ✅ |
| Starsze wydania | ❌ |

## Zgłoś podatność
**Nie otwieraj publicznego issue dla problemów z bezpieczeństwem.**

1. Przejdź do [karty Security](https://github.com/Rheinwolf/steam-idle-automation/security) i kliknij **Report a vulnerability** (prywatne zgłoszenie, widzi je tylko opiekun).
2. Opisz, czego dotyczy (program, wersja, system), jak to odtworzyć i co mógłby zrobić atakujący.
3. Nigdy nie dołączaj prawdziwego klucza API, ciasteczek Steam ani haseł.

## Co dalej
- Pierwszą odpowiedź dostaniesz w ciągu **7 dni**.
- Potwierdzone problemy są naprawiane jak najszybciej w nowym wydaniu, poważne w pierwszej kolejności.
- Jeśli chcesz, zostaniesz wymieniony w dzienniku zmian.
- Daj nam rozsądny czas na naprawę, zanim opowiesz o problemie publicznie.

## Szczególnie wrażliwe obszary
- **Ciasteczka logowania Steam** dla Free Packages (zapisane w Menedżerze poświadczeń Windows).
- **Klucz Steam Web API** w `config.json`.
- **Pilot w telefonie:** lokalny serwer WWW, kod parowania, certyfikat TLS i pinning.
- **Procesy worker**, które ładują `steam_api64.dll` / `steamclient64.dll`.
- **Sprawdzanie aktualizacji i instalatory.**

## Poza zakresem
- Problemy wymagające, by ktoś już kontrolował twój komputer lub konto Windows.
- Zasady lub limity samego Steam (np. limit darmowych licencji).
- Błędy w Steam, Windows lub innym oprogramowaniu, którego nie dostarczamy.

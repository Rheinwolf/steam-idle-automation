# Politique de sécurité

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · **Français** · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Ceci est une traduction. La version anglaise fait foi.

## Versions prises en charge
Seule la **dernière version** reçoit des correctifs de sécurité. Mets à jour avant de signaler – le programme pour PC et l'application mobile cherchent eux-mêmes les mises à jour.

| Version | Prise en charge |
|---|---|
| Dernière version 3.x | ✅ |
| Versions plus anciennes | ❌ |

## Signaler une vulnérabilité
**N'ouvre pas d'issue publique pour un problème de sécurité.**

1. Va dans l'[onglet Security](https://github.com/Rheinwolf/steam-idle-automation/security) et clique sur **Report a vulnerability** (signalement privé, seul le mainteneur le voit).
2. Décris ce qui est touché (programme, version, système), comment le reproduire et ce qu'un attaquant pourrait faire.
3. N'inclus jamais ta vraie clé API, tes cookies Steam ou tes mots de passe.

## Et ensuite
- Tu reçois une première réponse sous **7 jours**.
- Les problèmes confirmés sont corrigés au plus vite dans une nouvelle version, les plus graves d'abord.
- Tu es cité dans le journal des modifications si tu le souhaites.
- Laisse-nous un délai raisonnable pour corriger avant d'en parler publiquement.

## Zones particulièrement sensibles
- **Cookies de connexion Steam** pour les Free Packages (stockés dans le Gestionnaire d'identification Windows).
- **Clé Steam Web API** dans `config.json`.
- **Télécommande mobile :** serveur web local, code d'appairage, certificat TLS et épinglage.
- **Processus worker** qui chargent `steam_api64.dll` / `steamclient64.dll`.
- **Vérification des mises à jour et installateurs.**

## Hors périmètre
- Les problèmes qui exigent que quelqu'un contrôle déjà ton PC ou ton compte Windows.
- Les règles ou limites propres à Steam (par exemple la limite de licences gratuites).
- Les bugs de Steam, Windows ou d'autres logiciels que nous ne fournissons pas.

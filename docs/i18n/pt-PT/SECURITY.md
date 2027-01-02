# Política de segurança

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · [Português (BR)](../pt-BR/SECURITY.md) · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · **Português (Portugal)** · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Esta é uma tradução. A versão em inglês é a que prevalece.

## Versões com apoio
Só a **versão mais recente** recebe correções de segurança. Atualize antes de relatar – o programa para PC e a app de telemóvel procuram atualizações sozinhos.

| Versão | Apoio |
|---|---|
| Versão 3.x mais recente | ✅ |
| Versões antigas | ❌ |

## Relatar uma vulnerabilidade
**Não abra uma issue pública para problemas de segurança.**

1. Vá até à [separador Security](https://github.com/Rheinwolf/steam-idle-automation/security) e clique em **Report a vulnerability** (relato privado, só o responsável vê).
2. Descreva o que é afetado (programa, versão, sistema), como reproduzir e o que um atacante poderia fazer.
3. Nunca inclua a sua chave de API real, cookies do Steam ou palavras-passe.

## O que acontece depois
- Recebe uma primeira resposta em até **7 dias**.
- Problemas confirmados são corrigidos o quanto antes numa nova versão, os graves primeiro.
- Se quiser, é creditado no registo de alterações.
- Dê um prazo razoável para a correção antes de falar publicamente sobre o problema.

## Áreas especialmente sensíveis
- **Cookies de início de sessão do Steam** para Free Packages (guardados no Gestor de Credenciais do Windows).
- **Chave da Steam Web API** em `config.json`.
- **Controlo pelo telemóvel:** servidor web local, código de emparelhamento, certificado TLS e pinning.
- **Processos worker** que carregam `steam_api64.dll` / `steamclient64.dll`.
- **Verificação de atualizações e instaladores.**

## Fora do escopo
- Problemas que exigem que alguém já controle o seu PC ou a sua conta do Windows.
- Regras ou limites do próprio Steam (por exemplo, o limite de licenças gratuitas).
- Bugs no Steam, no Windows ou noutros programas que não distribuímos.

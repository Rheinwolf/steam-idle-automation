# Política de segurança

> 🌍 [English](../../../.github/SECURITY.md) · [Deutsch](../de/SECURITY.md) · [Français](../fr/SECURITY.md) · [Español](../es/SECURITY.md) · [Italiano](../it/SECURITY.md) · **Português (BR)** · [Nederlands](../nl/SECURITY.md) · [Polski](../pl/SECURITY.md) · [Русский](../ru/SECURITY.md) · [Українська](../uk/SECURITY.md) · [Türkçe](../tr/SECURITY.md) · [日本語](../ja/SECURITY.md) · [简体中文](../zh-CN/SECURITY.md) · [繁體中文](../zh-TW/SECURITY.md) · [한국어](../ko/SECURITY.md) · [العربية](../ar/SECURITY.md) · [हिन्दी](../hi/SECURITY.md) · [Bahasa Indonesia](../id/SECURITY.md) · [Tiếng Việt](../vi/SECURITY.md) · [ไทย](../th/SECURITY.md) · [বাংলা](../bn/SECURITY.md) · [اردو](../ur/SECURITY.md) · [Español (Latinoamérica)](../es-419/SECURITY.md) · [Português (Portugal)](../pt-PT/SECURITY.md) · [Bahasa Melayu](../ms/SECURITY.md) · [Čeština](../cs/SECURITY.md) · [Magyar](../hu/SECURITY.md) · [Română](../ro/SECURITY.md) · [Svenska](../sv/SECURITY.md) · [Ελληνικά](../el/SECURITY.md) · [Български](../bg/SECURITY.md) · [Dansk](../da/SECURITY.md) · [Suomi](../fi/SECURITY.md) · [Norsk bokmål](../nb/SECURITY.md) · [Hrvatski](../hr/SECURITY.md) · [Slovenčina](../sk/SECURITY.md) · [Lietuvių](../lt/SECURITY.md) · [Slovenščina](../sl/SECURITY.md) · [Latviešu](../lv/SECURITY.md) · [Eesti](../et/SECURITY.md) · [Gaeilge](../ga/SECURITY.md)

> ℹ️ Esta é uma tradução. A versão em inglês é a que prevalece.

## Versões com suporte
Somente a **versão mais recente** recebe correções de segurança. Atualize antes de relatar – o programa para PC e o app de celular procuram atualizações sozinhos.

| Versão | Suporte |
|---|---|
| Versão 3.x mais recente | ✅ |
| Versões antigas | ❌ |

## Relatar uma vulnerabilidade
**Não abra uma issue pública para problemas de segurança.**

1. Vá até a [aba Security](https://github.com/Rheinwolf/steam-idle-automation/security) e clique em **Report a vulnerability** (relato privado, só o mantenedor vê).
2. Descreva o que é afetado (programa, versão, sistema), como reproduzir e o que um atacante poderia fazer.
3. Nunca inclua sua chave de API real, cookies da Steam ou senhas.

## O que acontece depois
- Você recebe uma primeira resposta em até **7 dias**.
- Problemas confirmados são corrigidos o quanto antes em uma nova versão, os graves primeiro.
- Se quiser, você é creditado no registro de alterações.
- Dê um prazo razoável para a correção antes de falar publicamente sobre o problema.

## Áreas especialmente sensíveis
- **Cookies de login da Steam** para Free Packages (guardados no Gerenciador de Credenciais do Windows).
- **Chave da Steam Web API** em `config.json`.
- **Controle pelo celular:** servidor web local, código de pareamento, certificado TLS e pinning.
- **Processos worker** que carregam `steam_api64.dll` / `steamclient64.dll`.
- **Verificação de atualizações e instaladores.**

## Fora do escopo
- Problemas que exigem que alguém já controle seu PC ou sua conta do Windows.
- Regras ou limites da própria Steam (por exemplo, o limite de licenças gratuitas).
- Bugs na Steam, no Windows ou em outros programas que não distribuímos.

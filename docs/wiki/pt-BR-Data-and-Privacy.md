# Dados e privacidade

## Onde ficam meus dados?

Por padrão em **`Documentos/Steam Idle Automation`** – compartilhado pelos dois programas e todas as versões. *Configurações → Pasta de dados* permite trocar para: ao lado do programa (portable), a pasta de dados de apps do sistema ou qualquer pasta. Os arquivos existentes são copiados, nada é apagado.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `config.json` | todas as configurações |
| `done.json` / `achievements_done.json` | jogos concluídos (para parar e continuar) |
| `claimed_free.json` | pacotes grátis resgatados e pulados, contador de ativações |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | caches de dados da loja Steam; `free_cache.json` e `appdetails_cache.json` são salvos legíveis, um item por linha (3.3.8) |
| `steam_catalog.json` (3.6.2) | todos os caches, em pasta própria (padrão `<pasta de dados>\cache`, alterável nas configurações); novo na 3.6.2: `steam_catalog.json` = todo app da Steam com sua contagem de conquistas |
| `eta_stats.json` | o que a estimativa de tempo aprendeu |
| `window_python.json`, `window_flutter.json` | onde a janela estava da última vez (monitor, posição, tamanho, maximizada/tela cheia) |
| `first_seen.json` | quando um jogo apareceu pela primeira vez (proteção de reembolso) |
| `own_prices.json` | seus preços próprios (alvo preço por hora) |
| `free_watch.json`, `wishlist_alerts.json` | memória do vigia e do alarme de ofertas |
| `keys_redeemed.json` | chaves ativadas, **mascaradas** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certificado do controle pelo celular |
| `steam_idle.log` (+ partes) | arquivo de log |
| `savegames/`, `collections_backup/` | backups |
| `location.json` (por usuário) | qual pasta de dados está ativa |

## Arquivos legíveis e ordenados (3.6.0)

Todos os arquivos JSON são salvos legíveis, uma entrada por linha, ordenadas de A a Z e de 0 ao infinito (AppIDs pelo valor: 9, 10, 100). Uma entrada nova, por exemplo um jogo recém-verificado, vai para o seu lugar em vez do final. Listas cuja ordem importa (regras de coleções, resultados de busca, históricos) mantêm sua ordem. O arquivo de log não é alterado.

## Salvamento seguro e recuperação (3.4.5)

- Cada arquivo é gravado primeiro num arquivo temporário com nome único, verificado e só então substituído. Uma falha, queda de energia ou disco cheio deixam a versão anterior intacta.
- Antes de cada salvamento, a última versão boa fica guardada como `<arquivo>.bak` (uma cópia por arquivo). Se um arquivo estiver danificado ao iniciar, o programa o restaura automaticamente do `.bak`, guarda o danificado como `<arquivo>.corrupt` e avisa você.
- Os dois programas podem rodar ao mesmo tempo: o salvamento grava só as configurações que você realmente mudou e mantém as alterações do outro programa (para a mesma configuração, vale o salvamento mais recente). As listas de jogos concluídos são mescladas, nada se perde.
- Se o salvamento falhar (disco cheio, sem permissão de gravação), aparece uma mensagem clara – nunca é mostrado como salvo.

## O que vai para onde

- O programa fala **só** com a Steam (loja, comunidade, Web API) e – se você usar – com IsThereAnyDeal e GitHub (verificação de atualizações).
- Sem telemetria, sem conta conosco, sem nuvem.
- Controle pelo celular: celular ↔ PC direto, criptografado.

## Segredos

- **Senha da Steam:** nunca necessária, nunca guardada.
- **Cookies da loja:** no Windows no Gerenciador de Credenciais; em outros sistemas em `config.json` só com *Lembrar de mim* ligado.
- **Chave de API:** em `config.json`. O log esconde automaticamente chaves, cookies e códigos.
- Não compartilhe `config.json` nem prints das configurações.

## Apagar tudo

Desinstale o programa e apague `Documentos/Steam Idle Automation`. No Windows, remova o item `SteamIdleAutomation/FreePackagesCookies` do Gerenciador de Credenciais.

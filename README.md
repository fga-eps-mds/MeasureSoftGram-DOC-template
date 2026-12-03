# MeasureSoftGram — DOC (template)

Repositório template para o DOC de cada turma de EPS. Traz a **coleta de métricas** dos
repositórios do produto: os repositórios só avisam, e toda a regra de coleta fica aqui.

## O que vem pronto

| Coleta | Obrigatória? | Quando roda | Onde grava |
| --- | --- | --- | --- |
| SonarCloud de cada commit da `develop` (formato do `msgram extract`) | **sim** | aviso de merge na `develop` com CI verde | `coleta/data/<org>-<repo>-<data>-develop.json` |
| Painel do SonarCloud (Quality Gate, issues, histórico) | **sim** | aviso de merge na `develop` | `coleta/data/sonar/` |
| JSON de cada release, anexado nos *Assets* | **sim** | aviso de release publicada | `coleta/data/<org>-<repo>-<data>-<tag>.json` |
| Zenhub (sprints, pontos, backlog) | opcional | todo dia às 23:59 (Brasília) | `coleta/data/zenhub/velocity/` |
| GitHub (execuções de CI, issues, commits) | opcional | todo dia às 23:59 (Brasília) | `coleta/data/github/` |

As opcionais ligam e desligam em `coleta.yml` (`fontes.zenhub.ativo`, `fontes.github.ativo`).

## Como usar

1. **Criar o DOC da turma:** *Use this template > Create a new repository*.
2. **Editar `coleta.yml`:** organização, prefixo e lista dos repositórios, datas do semestre e
   das releases, e as fontes opcionais.
3. **Configurar a organização** (*Settings > Secrets and variables > Actions*):

   | Nome | Tipo | Para quê |
   | --- | --- | --- |
   | `DOC_REPOSITORIO` | variável | `organização/repositório` deste DOC |
   | `DOC_APP_CLIENT_ID` | variável | Client ID do GitHub App da organização |
   | `DOC_APP_PRIVATE_KEY` | secret | chave privada do GitHub App |
   | `SONAR_TOKEN` | secret | token do SonarCloud |
   | `ZENHUB_API_KEY` | secret | só com o Zenhub ligado (a chave é pessoal) |

   O GitHub App precisa estar instalado no DOC e nos repositórios do produto com
   *Contents: write*, e as variáveis e secrets liberados para esses repositórios.
4. **Em cada repositório do produto**, copiar `repos-do-produto/avisar-doc.yml` para
   `.github/workflows/` e trocar `ORGANIZACAO/REPOSITORIO-DOC` pelo nome deste DOC e
   `PREFIXO-DO-SEMESTRE` pelo prefixo dos forks (ex.: `2027.1-`). O prefixo faz o aviso ficar
   pulado no repositório central quando o arquivo chega lá pelo PR da `develop`. O repositório
   precisa de um workflow `Rodar Testes` que rode o scanner do SonarCloud no push da `develop`.
5. Se o DOC for privado: *Settings > Actions > General > Access*, liberar o uso dos workflows
   pelos repositórios da organização.

Faça o merge do DOC antes do `avisar-doc.yml` nos repositórios: sem o `avisar.yml` aqui, o aviso falha.

## Como funciona

```
fork do semestre (2027.1-Service)            DOC
  push na develop → Rodar Testes (Sonar) ──┐
  release publicada ───────────────────────┤
                                           ▼
                   avisar-doc.yml → avisar.yml ── repository_dispatch ──► coleta-evento.yml
                                                  {repositorio, evento, sha, tag}
```

O aviso não carrega regra nenhuma: só diz quem mudou, o que aconteceu e em qual commit. Toda a
coleta fica no DOC, então os repositórios nunca têm versões diferentes da mesma regra.

O `coleta-evento.yml` roda três jobs:

- **commit**: o SonarCloud só guarda a última análise. Se ela for do commit do aviso, grava o
  JSON; se a `develop` já andou, registra `substituido` e não grava. Avisos repetidos não coletam
  de novo (`coleta/data/sonar/eventos/<repo>/<sha>.json`). Roda sem fila, para nenhum aviso ser
  descartado.
- **painel**: compara a última análise de cada projeto com `coleta/data/sonar/analises.json` e
  coleta só os que mudaram. Roda em fila única para os snapshots não se sobrescreverem; se a fila
  descartar um aviso, a execução seguinte pega a mudança.
- **release**: grava o JSON da release, commita e anexa nos *Assets*.

## Forks do semestre e repositórios centrais

O `avisar-doc.yml` vai para o repositório central junto com o resto do código, no PR da
`develop` do fork para a `develop` central. Lá o aviso **fica pulado**: a condição
`startsWith(github.event.repository.name, 'PREFIXO-DO-SEMESTRE')` só é verdadeira nos forks.

- O central é permanente e o DOC é do semestre: o central não deve depender de um DOC que deixa
  de existir.
- Mesmo que um aviso do central chegue, o DOC recusa (`Aviso recusado`): só aceita repositórios
  da lista do `coleta.yml`. Dados do central nunca se misturam com os do semestre.
- A cada semestre, o `avisar-doc.yml` dos forks novos troca o prefixo e o nome do DOC; o que já
  está no central continua pulado.

## Rodar à mão

- *Actions > Coleta por evento > Run workflow*: `acao` = `painel` (com `forcar` para coletar
  mesmo sem análise nova) ou `release` (refaz JSON e anexo das releases novas).
- *Actions > Coleta de dados do dashboard > Run workflow*: Zenhub e GitHub.

## Testes

```bash
cd coleta
pip install -r requirements.txt
python -m unittest discover -s tests -t .
```

Os testes usam `coleta/tests/coleta-teste.yml`, e não o `coleta.yml` da turma.

## Estrutura

```
coleta.yml                     configuração da turma
.github/workflows/
  avisar.yml                   chamado pelos repositórios do produto
  coleta-evento.yml            SonarCloud: commit, painel e release
  coleta-dados.yml             Zenhub e GitHub, diário
repos-do-produto/avisar-doc.yml
coleta/
  scripts/                     coleta_evento, coleta_sonar, coleta_releases, coleta_zenhub, coleta_github
  src/                         clientes do SonarCloud e do Zenhub
  data/                        dados coletados
  tests/
```

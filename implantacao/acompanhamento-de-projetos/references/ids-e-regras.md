# IDs, campos e status (acompanhamento de projetos)

Conferido em 30/11/2026. Se algum ID falhar, redescubra e avise que este arquivo está desatualizado.

## Drive
| O quê | ID |
|---|---|
| Pasta dos documentos | `1MpcdvmP0nD6Kei4r2uECIrllKyiE22JE` |
| Modelo (Google Doc, "sem páginas") | `1WLW_cW9n5RqlHJLOeO1cc5LajYv1Bu5C91Y4h5Zowv8` (título "MODELO - AAAA.MM.DD - Acompanhamento de Projetos") |
| Planilha de clientes | `1Oto_3axZG2Ouvya5sDqLwaAsif8nZbufiO9-QniV2c4` (aba com `gid=1357994677`) |

Nome do documento gerado: `AAAA.MM.DD - Acompanhamento de Projetos` (data da coleta). Dois arquivos `.md` antigos com prefixo `MODELO - ` na mesma pasta estão obsoletos; ignore-os.

## ClickUp
Workspace `3029389`.

| Space | ID |
|---|---|
| Implantação | `49178874` |
| Manutenção | `90100423822` |
| Ordem de Serviço | `901313686455` |
| Dev (fora do escopo desta skill) | `49178861` |

- **Lista de OS:** `901304266034` ("Ordem de Serviço", pasta oculta no space Ordem de Serviço). Visão em quadro: `6-901304266034-2`.
- **Implantação, pastas a ignorar:** `TEMPLATE` (`90132446444`) e `INDICADORES` (`901315312287`).

### Status da lista de OS (nomes exatos, em minúsculas)
Acompanhados: `aguardando estimativa`, `aguardando estimativa dev`, `aguardando produção`, `pendente liberação finance`.
Outros existentes: pendente, estimada, em negociação, liberado pelo financeiro, para implantação, para helpdesk, para desenvolvimento, em andamento, suspensa, licenças provisórias, serviço contratado iniciad, entregue / iniciado em pro, faturamento encaminhado, perdida, o processo, arquivadas, clientes cancelados, finalizada.

### Status das tarefas de Manutenção
- Abertos: `para fazer`, `agendado`, `em implantação`, `pend. cliente`, `pend. gerência`, `pend. dev`.
- Concluídos (tipo "done"): `entregue`, `reg. tempo`, `liberado para help`, `manutenção`, `não implantado`.
- Fechado: `finalizada e validada`.
O filtro de tarefas do ClickUp devolve os concluídos do tipo "done" junto com os abertos; filtre por status quando quiser só os abertos.

### Campos personalizados (definidos no space Manutenção)
| Campo | ID | Tipo |
|---|---|---|
| Diretoria | `4c527eda-d4ef-4b58-8a4c-edaeded7b008` | dropdown, **uma única opção**: "Monitorado pela Diretoria" (`c76dbc0d-101d-48ff-a754-cf5195fb9b93`) |
| Organização | `226c62b2-cdda-4e82-bf87-ab1efd6b6b02` | dropdown de siglas (ex.: CDLA, CDE, SAO_CARLOS) |
| Retorno prometido | `f37067ff-c757-4561-ac62-5b512e66d548` | data |
| Tipo de atividade | `099594f1-5ec7-45ef-a781-805578e41e43` | dropdown |
| Modo | `65673f85-eada-415b-b3e8-070c4f465f41` | dropdown |
| Fornecedor de integração | `af6d33f6-f431-4233-a30f-2b3cab6a1d08` | dropdown |

**Não existem:** *Solicitante interno* e os níveis *Encaminhado* e *Escalado* do campo Diretoria. O Alessandro decidiu não criá-los. Reportar como "campo inexistente" em Lacunas.

Filtro de Diretoria no space inteiro: campo `4c527eda-…`, operador `IS NOT NULL`, `space_ids = ["90100423822"]`. Em 30/11/2026 voltaram 12 tarefas (9 em listas "Manutenção" e 3 em listas de OS).

### Campos de Implantação (nas listas do space Implantação; levantados em 30/11/2026)
| Campo | ID | Observação |
|---|---|---|
| Status (do projeto) | `04f6a1a9-5902-4c69-bc6e-5abb83e360c1` | No prazo, Em risco, Crítico, Paralisado |
| Go-live Baseline | `6d70a53e-8094-48b8-9a31-590b26368a04` | data |
| Go-live Previsto | `75f600d8-5b95-47a1-b8fe-dbede957933b` | data |
| Etapa | `f0613131-2f19-4173-b7fc-82f99c086df9` | 11 etapas, de "1. Planejamento e Gestão" a "11. Encerramento do Projeto" |
| Porte - IMP | `c1d94835-812a-4cdb-9254-b48dc73ed09e` | Pequeno a Extra grande |
| Tipo do projeto | `ac6bce53-ebe7-4638-99c6-f743d51b8aac` | Novo cliente, Nova unidade |
| Categoria | `a1aa3fc4-6eb5-4e0a-b910-9ff185c61c22` | RIS, LIS, Oftalmo, Medical, Especialidades |

Na primeira rodada, as macros de CEDRUL e LCF Corporativo **não tinham nenhum desses campos preenchidos** (só Diretoria e Organização). Tarefa que não tem valor não aparece em `custom_fields` do `get_task`; isso é lacuna, não erro de leitura.

### Listas e tarefas de Implantação (30/11/2026)
- CEDRUL: lista `901319883268` (OS 8941), macro `17txe6yj5tx`.
- LCF: listas `901301881300` (OS 1267), `901305352680` (Backlog de Desenvolvimento), `901316761624` (LCF Corporativo); macro ativa `17txe6ybvxd` ("Implantação Naja no Corporativo").
- Projetos têm a tag `#statussemanal` na macro. Essa tag também aparece em muitas tarefas de Manutenção e marca o que deve ter status semanal; use-a para localizar as macros.
- Status de tarefas em listas de projeto de Implantação: em implantação, em andamento, para fazer, entregue, manutenção, reg. tempo. "reg. tempo" são registros de horas, não demanda.

## Observações de estrutura (30/11/2026)
- Space Implantação tinha apenas 2 clientes ativos: CEDRUL (lista `OS 8941 | Cedrul [PB.CEDRUL]`) e LCF (listas "OS 1267 | Laboratório Clementino Fraga", "LCF | Backlog de Desenvolvimento" e "LCF Corporativo"). Projeto "para implantação" sem pasta aqui é um achado, não um erro.
- Space Manutenção tinha 77 listas com "Manutenção" no nome (uma delas, "Valle Imagem", com quebra de linha no nome). Pasta "Clientes Doctor" tem 9 listas de consultórios sem "Manutenção" no nome: fora do escopo.
- Folder color do ClickUp (vermelho = cliente cancelado) **não é acessível** pelo conector. Convenção adotada: pasta cancelada recebe o prefixo `[CANCELADO]` no nome.
- A lista "Hosp. São Camilo | Manutenção" continha a OS 10757 da Clínica Médica Cuidar (possível lista errada).
- Referência de volume em 30/11/2026: 216 tarefas abertas em listas "Manutenção" (44 checklists de módulos, 49 paradas há mais de 180 dias, 14 entre 91 e 180 dias, 109 vivas); 64 vencidas; fila de OS com 37 tarefas (2 aguardando estimativa, 30 aguardando estimativa dev, 0 aguardando produção, 5 pendente liberação finance), todas sem responsável. Use só como termo de comparação; recalcule sempre.

## Planilha de clientes: como ler (30/11/2026)
- Abas: Organizações (A1:E153: Nome Organização, Sigla Organização, Nome Fortes do Grupo Econômico, Nível, Pasta Clickup), Clientes, Projetos, Unidades, Centro de Resultados FORTES, FORTES Grupo de Clientes.
- `read_file_content` devolve só uma **amostra** (cerca de 22 linhas por aba). Para a tabela inteira, use `download_file_content` com `exportMimeType: text/csv`: devolve a **primeira aba (Organizações)** completa e salva em arquivo para uso com Python.
- Valores de Nível: Estratégico, Importante, Normal, **Cancelado** (2 clientes: LAK e IMAGEM_TO) e vazio (57 linhas). Cancelado fica de fora, como `[CANCELADO]`.
- Estratégico (6): CDE, CDLA, Clínica Exame, LCF, Omnimagem, São Carlos. Importante (8): Boghos Boyadjian (sigla BOGHOS), Centro Avançado, Diagnose, IOFV, Opty, Otos, Radiogenesis, Sonolayer.
- O ClickUp usa BOGHOS_DOM_LUIS e BOGHOS_RUI_BARBOSA no campo Organização; a planilha só traz a pasta Dom Luis. Registre a divergência.
- Para achar o cliente de uma OS, use a sigla comercial entre colchetes (`[CE.SOPAI]`); a aba Clientes liga siglas comerciais à organização (ex.: `[PE.OFTMAX]` Oftalmax pertence à OPTY). Clientes que não estão na aba Organizações (Clinicor, Cardio Check-UP, CVCO, São Raimundo Nonato) ficam como "não encontrado na planilha".

## Listas "Manutenção" dos 14 clientes Estratégico e Importante (30/11/2026)
BOGHOS: `901327708718` (Dom Luis), `174699812` (Rui Barbosa). CDE `180925127`. CDLA `901301551728`. Centro Avançado `174699928`. Clínica Exame `901324271672`. Diagnose `174699987`. Omnimagem `175126048`. Opty `174700102`. Otos `174700106`. Radiogenesis `205007215`. São Carlos: `175126035`, `901327714540` (Beroaldo Jurema), `901327714767` (Ibiapaba), `901327748471` (CDI), `174700117` (Ensino). Sonolayer `175126036`. IOFV e LCF não têm lista com "Manutenção" no nome. Redescubra a cada rodada; esta lista é só referência.

## Reuniões gravadas: o que aprendi
- `list_meetings` devolve também reuniões **sem `calendar_event_id`** e gravações com `state: failed` (título genérico "Meeting: Google Meet"). Todas as falhas entram como lacuna (data e título).
- Reunião sem evento do calendário, ou com título de evento que não começa por "SIGLA - ", é "sem cliente identificado", mesmo que o título em inglês gerado pela ferramenta cite um cliente. Não atribua por palpite.
- Na primeira rodada: 19 reuniões em 14 dias, 9 falhas, 10 sem cliente, 0 identificadas.

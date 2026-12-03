---
name: nome-da-skill
description: Use esta skill quando [situação em que ela deve ser usada]. Dispara com frases como "exemplo de frase 1", "exemplo de frase 2" e "exemplo de frase 3". Não use quando [situação parecida que NÃO deve disparar esta skill].
versao: 0.1.0
---

<!--
COMO USAR ESTE MODELO
1. Copie esta pasta para <área>/<nome-da-skill>/ (ex.: helpdesk/triagem-de-chamados/).
2. O campo `name` deve ser igual ao nome da pasta: só minúsculas, números e hifens.
3. A `description` é o que faz o Claude decidir usar a skill: diga QUANDO usar e
   dê exemplos reais de frases que devem dispará-la.
4. Pastas opcionais: scripts/ (scripts auxiliares), templates/ (modelos de saída),
   exemplos/ (exemplos de saída já validados).
5. Rode `python scripts/validar-skills.py` antes de commitar.
6. Apague este comentário.
-->

# Nome da Skill

## Objetivo

Descreva em uma ou duas frases o resultado que esta skill entrega e para quem.

## Quando usar

- Situação 1 em que esta skill deve ser usada.
- Situação 2.
- **Não usar quando:** situação parecida em que outra skill (ou nenhuma) é a certa.

## Entradas necessárias

| Entrada | Obrigatória? | De onde vem | Observação |
|---|---|---|---|
| Exemplo: nome do cliente | Sim | Pergunta ao usuário | |
| Exemplo: período | Não | Padrão: mês atual | |

Se faltar uma entrada obrigatória, pergunte antes de continuar. Não invente dados.

## Passo a passo

1. Primeiro passo.
2. Segundo passo.
3. Terceiro passo.
4. Revise o resultado contra os critérios de qualidade abaixo antes de entregar.

> **Aviso — tarefas no ClickUp:** se esta skill criar tarefas no ClickUp, ela deve
> primeiro mostrar TODOS os dados de cada tarefa (nome, lista, descrição, responsável,
> prazo, prioridade, tags e campos personalizados) e só criar depois da confirmação
> explícita do Alessandro. Nunca crie tarefas sem essa confirmação.

## Critérios de qualidade

- [ ] Critério 1 (ex.: todos os números conferem com a fonte).
- [ ] Critério 2 (ex.: linguagem clara, sem jargão desnecessário).
- [ ] Nenhum dado sensível de cliente ou paciente exposto sem necessidade.
- [ ] Nota "criado pelo claude" presente em todo documento gerado.

## Formato de saída

Descreva o formato da entrega (ex.: documento .docx, mensagem curta, tabela, lista de tarefas).
Se houver um modelo, guarde-o em `templates/` e referencie aqui.

**Regra fixa:** todo documento gerado por esta skill deve incluir a nota **"criado pelo claude"**.

## Exemplos

### Exemplo 1

**Pedido:** "frase de exemplo do usuário"

**Resultado esperado:** resumo do que a skill entrega. Exemplos completos e validados ficam em `exemplos/`.

## Histórico de versões

| Versão | Data | O que mudou |
|---|---|---|
| 0.1.0 | AAAA-MM-DD | Versão inicial. |

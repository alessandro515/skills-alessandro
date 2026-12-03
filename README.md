# Skills do Alessandro

Repositório privado com minhas skills pessoais e de gestão para o Claude.
Ele é a **fonte da verdade**: toda skill nasce e é editada aqui, e só as versões validadas são instaladas no Claude.

## Organização

```
./
├── README.md
├── .gitignore
├── scripts/
│   └── validar-skills.py   # valida a estrutura de todas as skills
├── ceo/                    # áreas: cada uma guarda uma pasta por skill
├── producao/
├── desenvolvimento/
├── helpdesk/
├── implantacao/
├── pessoal/
├── _templates/
│   └── SKILL.md            # modelo para novas skills
└── _arquivo/               # skills aposentadas
```

### Convenção

- **Uma pasta por skill dentro da área.** Exemplo: `helpdesk/triagem-de-chamados/`.
- **Nome em minúsculas e hifens** (sem acentos, sem espaços). O `name` no frontmatter do `SKILL.md` deve ser igual ao nome da pasta.
- Dentro de cada skill:
  - `SKILL.md` (obrigatório): instruções da skill, com `name`, `description` e `versao` no frontmatter.
  - `scripts/` (opcional): scripts auxiliares.
  - `templates/` (opcional): modelos de saída.
  - `exemplos/` (opcional): exemplos de saída já validados.
- Pastas que começam com `_` (`_templates`, `_arquivo`) não são skills ativas e são ignoradas pela validação.

## Ciclo de trabalho

1. **Criar:** copie `_templates/SKILL.md` para `<área>/<nome-da-skill>/SKILL.md` e preencha.
2. **Editar e testar** aqui no repositório.
3. **Validar:** rode `python scripts/validar-skills.py`. Ele precisa terminar sem erros.
4. **Commitar a cada mudança validada**, atualizando a `versao` e o histórico de versões no `SKILL.md`.
5. **Instalar no Claude só o que foi validado.**
6. **Reinstalar no Claude sempre que a versão mudar**, e atualizar a tabela abaixo.
7. **Aposentar:** mova a skill para `_arquivo/` em vez de apagar.

## Regra de segurança

**Nunca guarde neste repositório:** senhas, tokens, chaves de API, arquivos `.env`, certificados, nem dados de clientes ou pacientes (nomes, documentos, prontuários, contatos etc.).
Exemplos em `exemplos/` devem usar dados fictícios ou anonimizados. O `.gitignore` ajuda, mas não substitui o cuidado.

## Índice de skills

| Nome | Área | Versão | Instalada no Claude? |
|---|---|---|---|
| | | | |

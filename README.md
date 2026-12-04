# GuardAI — Agente de IA para Análise de Vulnerabilidades

Especialização defensiva do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para apoiar estudos de **AppSec**, análise de riscos e mitigação de vulnerabilidades. O agente atua como mentor: identifica o contexto antes de orientar, distingue fatos de hipóteses e documenta recomendações e riscos residuais.

> **Projeto educacional.** A especialização é definida por arquivos Markdown (skill, conhecimento e persona): **nenhum modelo foi treinado**. Os exemplos e testes devem ser usados apenas em ambientes próprios ou autorizados.

## Objetivo e diferencial

O GuardAI foi criado para tornar as respostas de segurança **mais justificadas e comparáveis**, sem substituir a atuação humana. A melhoria escolhida para o desafio foi um **relatório padronizado de vulnerabilidades**, com avaliação qualitativa de impacto, probabilidade e severidade, além de evidências, recomendações, validação e riscos residuais.

A skill orienta o agente a:

- Perguntar o contexto essencial **antes** de sugerir comandos ou mudanças de configuração.
- Separar vulnerabilidades confirmadas de situações que ainda precisam de verificação.
- Considerar confidencialidade, integridade e disponibilidade (tríade CIA).
- Utilizar CWE, CVE, OWASP e MITRE ATT&CK somente quando houver relação fundamentada.
- Explicar correções defensivas sem modificar arquivos ou executar testes ativos sem autorização.
- Aplicar uma matriz qualitativa educacional de severidade, documentada na base de conhecimento (não equivalente ao CVSS).

## Estrutura e arquivos da especialização

```text
guardai-dio-agent/
├── AGENTS.md                              # Registra a nova skill e a base de conhecimento
├── README.md                              # Documentação do projeto
├── agent/
│   ├── persona.md                         # Acrescenta a identidade GuardAI
│   └── knowledge/
│       └── security-basics.md             # Fundamentos, tríade CIA e matriz de riscos
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md                       # Regras e fluxo de análise para o agente
│       └── README.md                      # Guia da habilidade para pessoas
├── lab/
│   └── app.py                             # Login didático após correção do SQL Injection
├── tests/
│   └── test_lab_app.py                    # Testes automatizados do laboratório
└── docs/
    └── evidencias/                       # Prints reais dos experimentos no Hermes
```

Os demais arquivos e skills do DIO Agent original foram preservados.

| Arquivo | Alteração realizada |
|---|---|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Nova skill: coleta de contexto, classificação, mitigação e formato de relatório. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Descrição, exemplos e limitações da skill. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Conceitos de ameaça, vulnerabilidade e risco; tríade CIA e matriz qualitativa. |
| [`agent/persona.md`](agent/persona.md) | Especialização defensiva integrada à persona educacional. |
| [`AGENTS.md`](AGENTS.md) | Registro da skill e referência à nova base de conhecimento. |
| [`lab/app.py`](lab/app.py) e [`tests/test_lab_app.py`](tests/test_lab_app.py) | Exemplo de mitigação de SQL Injection e testes locais de regressão. |

## Como executar com o Hermes

**Pré-requisitos:** Python 3 para os testes; um harness compatível para o agente. Neste projeto, os testes conversacionais foram realizados com o **Hermes** pelo terminal do VS Code, usando **WSL / Ubuntu 24.04**, com modelos configurados pela autora.

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Abra a pasta **raiz** deste repositório no VS Code: a mesma pasta que contém `AGENTS.md`.
3. Abra um terminal nesse diretório. Se utilizar WSL no Windows, inicie a distribuição e **confirme que continua dentro da pasta do projeto**.
4. Execute `hermes` e faça uma pergunta de segurança. O agente deverá localizar as instruções em `AGENTS.md` e carregar a skill conforme o contexto.

Exemplo no terminal do VS Code:

```powershell
# Executado no PowerShell, a partir da raiz do projeto
wsl -d Ubuntu-24.04
```

```bash
# Já dentro do WSL, na raiz do projeto
ls AGENTS.md
hermes
```

Se `ls AGENTS.md` não localizar o arquivo, entre na pasta correta antes de executar o agente. **Não é necessário enviar chaves de API ou credenciais ao repositório.**

### Exemplos de perguntas

**Teste de coleta de contexto:**

> Tenho um servidor Ubuntu de laboratório exposto à internet. Como posso melhorar sua segurança?

**Teste do relatório padronizado:**

> É um cenário fictício de laboratório próprio, com Ubuntu 24.04, SSH na porta 22 e PostgreSQL na porta 5432 acessíveis pela internet. O SSH permite autenticação por senha, o firewall está desativado e não existe limitação de tentativas. Quero apenas uma análise defensiva, sem executar comandos ou realizar conexões. Utilize o formato padronizado da sua skill e a matriz de severidade da base de conhecimento.

## Laboratório: SQL Injection (CWE-89)

O laboratório utilizou uma função Python de autenticação em SQLite que **inicialmente** concatenava as entradas na consulta SQL. O Hermes analisou o código, identificou a possibilidade de desvio de autenticação e sugeriu consultas parametrizadas. A versão atual de [`lab/app.py`](lab/app.py) já contém a correção:

```python
query = "SELECT * FROM users WHERE username = ? AND password = ?"
cursor.execute(query, (username, password))
```

Os valores agora são enviados como parâmetros: uma entrada de usuário não altera a sintaxe da consulta. O fechamento da conexão também é garantido mesmo em caso de exceção.

**Validação local:** os testes criam um banco SQLite temporário, verificam login válido, credenciais incorretas, entradas com padrões de injeção e fechamento da conexão em caso de erro. Para executá-los **na raiz do projeto**:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

**Limitação importante:** este código é apenas uma demonstração de mitigação de SQL Injection. Ele ainda compara senhas diretamente com o banco, simplificação **inadequada para produção**. Uma autenticação real precisaria de hashing apropriado de senhas, controles contra tentativas repetidas e outros mecanismos de segurança. Não há uma aplicação web nem um servidor Ubuntu real sendo auditado aqui.

## Testes e evidências

Todos os arquivos citados abaixo estão em [`docs/evidencias/`](docs/evidencias/). Os prints documentam execuções do Hermes, não uma auditoria externa nem testes em infraestrutura pública.

| Etapa | Evidência | O que demonstra |
|---|---|---|
| Configuração inicial | [`01-Hermes.png`](docs/evidencias/01-Hermes.png) | Hermes funcionando com o DIO Agent. |
| Verificação do agente base | [`02.png`](docs/evidencias/02.png), [`03.png`](docs/evidencias/03.png), [`04.png`](docs/evidencias/04.png), [`05.png`](docs/evidencias/05.png) | Uso das skills originais antes da especialização de segurança. |
| Análise de SQL Injection | [`06.png`](docs/evidencias/06.png), [`07.png`](docs/evidencias/07.png) | Prompt e identificação das fragilidades do login vulnerável. |
| Proposta de mitigação | [`08.png`](docs/evidencias/08.png), [`09.png`](docs/evidencias/09.png) | Orientação de código mais seguro e riscos adicionais, incluindo senhas. |
| Validação da correção | [`10.png`](docs/evidencias/10.png) | Releitura do código corrigido e execução dos testes pelo Hermes. |
| Primeiro teste da skill | [`11-inicial.png`](docs/evidencias/11-inicial.png) | O agente sugeriu comandos antes de concluir a coleta de contexto. |
| Reteste após refinamento | [`12.png`](docs/evidencias/12.png) | O agente fez uma pergunta de contexto antes de sugerir ações. |
| Avaliação de riscos | [`13.png`](docs/evidencias/13.png) | Relatório estruturado sobre um cenário fictício com SSH e PostgreSQL expostos. |

### Evolução observada: antes e depois

Na primeira execução da nova skill, o Hermes identificou corretamente o tema, mas **recomendou comandos de configuração antes de perguntar quais serviços estavam expostos**. Ajustei o `SKILL.md` para obrigar a coleta de contexto: quando faltam informações essenciais, o agente faz uma pergunta por vez e aguarda a resposta.

**Primeira resposta — comandos antes da pergunta:**

![Primeiro teste da especialização, anterior ao refinamento](docs/evidencias/11-inicial.png)

**Nova resposta — pergunta antes de recomendações:**

![Reteste da especialização após o refinamento](docs/evidencias/12.png)

### Exemplo de relatório padronizado

No cenário fictício de Ubuntu com SSH e PostgreSQL acessíveis pela internet, o agente classificou o risco de tentativas repetidas de autenticação SSH como **crítico** e a exposição do PostgreSQL como **alto**, segundo **a matriz qualitativa própria do GuardAI**. Essas classificações são condicionadas às informações fornecidas, não resultados de uma inspeção real dos serviços.

![Relatório de risco de cenário fictício criado pelo Hermes](docs/evidencias/13.png)

## Limitações e uso responsável

- O GuardAI é um **mentor educacional**, não um scanner de segurança nem substituto de auditoria profissional.
- O agente pode cometer erros; evidências e classificações devem ser revisadas criticamente.
- A matriz qualitativa organiza análises, mas não substitui CVSS ou avaliação formal de risco.
- Não realize testes ativos em sistemas sem autorização. Os exemplos deste repositório não exigem conexão a sistemas externos.
- O repositório não inclui credenciais, bancos locais nem configurações privadas de provedores de modelos.

## Créditos

Desenvolvido como evolução do projeto-base [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da [Digital Innovation One](https://dio.me), para o desafio **GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades**.

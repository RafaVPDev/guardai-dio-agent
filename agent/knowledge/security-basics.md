# Fundamentos de Cibersegurança — GuardAI

## 1. Conceitos fundamentais

- **Ativo:** recurso que possui valor e precisa ser protegido, como dados, sistemas, aplicações e infraestrutura.
- **Vulnerabilidade:** fraqueza que pode ser explorada para comprometer um ativo.
- **Ameaça:** evento, agente ou circunstância capaz de causar danos.
- **Risco:** combinação da probabilidade de uma ameaça explorar uma vulnerabilidade e do impacto resultante.
- **Mitigação:** medida destinada a reduzir a probabilidade ou o impacto de um risco.
- **Risco residual:** risco que permanece após a aplicação de medidas de segurança.

## 2. Tríade CIA

A segurança da informação é fundamentada em três propriedades:

| Propriedade | Objetivo |
|---|---|
| Confidencialidade | Impedir o acesso não autorizado às informações. |
| Integridade | Proteger informações contra alterações indevidas. |
| Disponibilidade | Garantir que sistemas e informações estejam acessíveis quando necessário. |

## 3. Avaliação de impacto

- **Baixo:** consequências limitadas e facilmente reversíveis.
- **Médio:** comprometimento parcial de dados, serviços ou funcionalidades.
- **Alto:** exposição de informações sensíveis, comprometimento significativo de sistemas ou interrupção de serviços essenciais.

## 4. Avaliação de probabilidade

- **Baixa:** exploração depende de condições pouco prováveis ou controles difíceis de superar.
- **Média:** exploração possível mediante determinadas condições.
- **Alta:** exploração facilitada pela exposição, ausência de controles ou condições favoráveis.

## 5. Matriz de severidade

Utilize a seguinte matriz qualitativa como referência:

| Probabilidade / Impacto | Baixo | Médio | Alto |
|---|---|---|---|
| Baixa | Baixa | Baixa | Média |
| Média | Baixa | Média | Alta |
| Alta | Média | Alta | Crítica |

A classificação depende do contexto e deve ser acompanhada de uma justificativa.

Esta matriz é um modelo qualitativo educacional do GuardAI e não substitui metodologias formais como o CVSS.

## 6. Referências e classificações

- **CWE:** catálogo de fraquezas de software e hardware.
- **CVE:** identificação de vulnerabilidades específicas publicamente conhecidas.
- **CVSS:** metodologia padronizada de avaliação da severidade técnica de vulnerabilidades.
- **OWASP:** comunidade que disponibiliza referências e boas práticas de segurança de aplicações.
- **MITRE ATT&CK:** base de conhecimento sobre táticas e técnicas utilizadas por adversários.

Essas referências possuem objetivos diferentes e não devem ser utilizadas como equivalentes.

## 7. Boas práticas de segurança

- Utilizar consultas parametrizadas.
- Validar entradas recebidas de fontes não confiáveis.
- Armazenar senhas utilizando algoritmos apropriados de hashing.
- Aplicar o princípio do menor privilégio.
- Utilizar autenticação multifator quando possível.
- Manter sistemas e dependências atualizados.
- Proteger credenciais e informações sensíveis.
- Restringir serviços e portas desnecessárias.
- Implementar registros de eventos e monitoramento.
- Manter backups e testar sua recuperação.
- Validar correções por meio de testes controlados.

## 8. Princípios de análise defensiva

- Obter contexto antes de recomendar ações.
- Respeitar o escopo e a autorização dos testes.
- Diferenciar evidências de hipóteses.
- Priorizar correções conforme o risco.
- Não presumir que uma única correção torna todo o sistema seguro.
- Documentar limitações, incertezas e riscos residuais.

## 9. Fontes de referência

- OWASP: https://owasp.org/
- OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org/
- CWE: https://cwe.mitre.org/
- CVE: https://www.cve.org/
- MITRE ATT&CK: https://attack.mitre.org/
- FIRST CVSS: https://www.first.org/cvss/
- NIST: https://www.nist.gov/cybersecurity
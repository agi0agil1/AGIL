# CAV — Adaptive verification / Адаптивная верификация

**Status: HYPOTHESIS / design proposal.** Not implemented or validated here. This is a candidate research method, not an adopted AGIL core requirement.

## Главное за минуту

Несколько моделей могут согласиться из-за общего ошибочного источника. CAV предлагает выбирать проверки с учётом зависимостей между свидетельствами, их стоимости и способности различать конкурирующие объяснения.

```mermaid
flowchart TD
 A[Общая ошибочная предпосылка] --> B[Проверка 1]
 A --> C[Проверка 2]
 B --> D[Ложное согласие]
 C --> D
 E[Независимое свидетельство] --> F[Проверка предпосылки]
 F --> G[Пересмотр вывода]
```

## Algorithm

```mermaid
flowchart TD
 H[Claim and scope] --> G[Map assumptions and dependencies]
 G --> T[Choose admissible informative test]
 T --> R[Execute and record evidence]
 R --> Q{Decision criteria met?}
 Q -->|Refuted| X[Record counterexample]
 Q -->|Supported| S[Record scoped result]
 Q -->|No and budget remains| G
 Q -->|Budget exhausted| U[Inconclusive]
```

The graph is a provisional model of shared assumptions, data, tools and error sources. Missing edges do not establish independence.

For a finite set of competing hypotheses, a candidate selection rule is:

$$
v^* = \arg\max_{v\in\mathcal V_{adm}} [I(H;R_v\mid E)-\lambda C(v)]
$$

Here H is a random hypothesis index, R is a prospective test outcome, E is current evidence, and C is cost. The rule requires a specified probability model; it does not by itself guarantee reliable inference or account for unknown hypotheses.

| Verification layer | Question |
|---|---|
| Semantic | Is the claim well defined? |
| Logical | Does the conclusion follow? |
| Structural | Which assumptions are shared? |
| Countermodel | Can a valid case refute it? |
| Empirical | What do observations or computations show? |
| Scientific | Is the result already known? |
| Reflexive | Are the checks themselves reliable? |

## Candidate experiment

Compare majority voting, critique, information-gain selection without dependency information, and dependency-aware selection. Match observable inputs, tools and total query budget; any dependency metadata must be available to all strategies. Use development seeds for tuning and held-out seeds for evaluation. Predefine effect margin, paired uncertainty, coverage, false acceptance, false rejection, cost and an inconclusive outcome. Report negative results. Synthetic correlated errors do not establish real-world model performance. Novelty requires a literature review.

This is a separate candidate experiment; it does not replace the existing semantic-core pilot in AGIL.

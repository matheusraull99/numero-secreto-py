# Número Secreto

> 🟢 Júnior — Adivinhe o número com dicas de temperatura e direção

## Diagrama

```mermaid
flowchart TD
    A([Início]) --> B[Sortear número 1-100]
    B --> C[Ler tentativa]
    C --> D{Acertou?}
    D -->|Sim| E[🎉 Vitória]
    D -->|Não| F[Calcular diff]
    F --> G[Dica quente/frio + direção]
    G --> H{Tentativas esgotadas?}
    H -->|Sim| I[Game over]
    H -->|Não| C
    E & I --> J{Jogar de novo?}
    J -->|Sim| B
```

## Tecnologias

- Python 3.11+

## Como usar

```bash
python main.py
```

## Estrutura

```
numero-secreto-py/
└── main.py
```

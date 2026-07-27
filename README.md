# Copa do Mundo 2026 — Simulador Eliminatório

Simulador de oitavas, quartas, semifinal e final desenvolvido com Python e SQLite.

## Requisitos

- Python 3.10 ou superior
- Nenhuma dependência externa

## Execução

```bash
python main.py
```

O comando original também continua disponível:

```bash
python copa.py
```

Na inicialização, escolha `S` para informar as 16 seleções manualmente ou qualquer outra opção para usar as equipes padrão. Empates são decididos nos pênaltis.

## Arquitetura

```text
main.py / copa.py (atalhos de execução)
  └─ app/
       ├─ main.py (composição das camadas)
       ├─ presentation/cli.py (interface de terminal)
       ├─ validators/copa_validator.py (validação das entradas)
       ├─ services/copa_service.py (regras de negócio e simulação)
       ├─ repositories/campeonato_repository.py (consultas e persistência)
       ├─ infrastructure/database.py e schema.sql (SQLite)
       └─ core/exceptions.py (exceções da aplicação)
```

### Responsabilidades

| Camada | Responsabilidade |
| --- | --- |
| `app/main.py` | Configura logs, inicializa dependências e trata falhas de persistência. |
| `app/presentation/` | Lê dados do terminal e apresenta resultados e consultas. |
| `app/validators/` | Valida equipes, fases e opções de menu. |
| `app/services/` | Executa as regras da simulação e define classificados, campeão e vice. |
| `app/repositories/` | Salva e consulta dados no SQLite. |
| `app/infrastructure/` | Configura conexão, transações e o esquema do banco. |
| `app/core/` | Centraliza exceções compartilhadas. |

## Banco e logs

- O banco local é criado em `copa2026.db`.
- Falhas de SQLite são convertidas em `ErroDePersistencia`; o detalhe técnico fica registrado em `copa.log`.
- Os dois arquivos são locais e não são versionados pelo Git.

## Consultas disponíveis

Após a simulação, o menu permite consultar:

- equipe com mais gols;
- equipe com menos gols sofridos;
- quantidade de partidas por fase;
- campeão mais recente;
- partidas de uma seleção;
- vencedores de uma fase.

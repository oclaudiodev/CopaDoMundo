# Copa do Mundo 2026 Simulador da Fase Eliminatória

Simulador das fases eliminatórias da Copa do Mundo 2026 desenvolvido em **Python + SQLite**.
O programa simula oitavas, quartas, semifinal e final, armazenando todos os dados em banco de dados relacional com consultas SQL.

---

 ## Pré-requisitos

- Python 3.8 ou superior
- Nenhuma biblioteca externa necessária — usa apenas módulos nativos (`sqlite3`, `random`)

**Recomendado (opcional):**
- [VSCode](https://code.visualstudio.com/) ou [PyCharm](https://www.jetbrains.com/pycharm/) — editor para visualizar e editar o código
- [DB Browser for SQLite](https://sqlitebrowser.org/) — para visualizar o banco de dados graficamente

---

## Como Executar

```bash
# 1. Clone o repositório (no GitHub)
git clone https://github.com/oclaudiodev/copaDoMundo.git

# 2. Entre na pasta do projeto
cd copaDoMundo

# 3. Execute o simulador
py copa.py
```

---

## Funcionamento

Ao iniciar, o programa pergunta se você quer inserir os times manualmente.

| Entrada | Comportamento |
|--------|---------------|
| `S` ou `s` | Você insere os nomes das 16 seleções na ordem que quiser, montando o chaveamento do jeito que preferir |
| Qualquer outra tecla | O programa usa 16 seleções pré-definidas e já inicia a simulação automaticamente |

Em ambos os casos, o programa vai exibindo os resultados jogo a jogo — quem avançou, quem foi eliminado — até chegar ao campeão. Empates são resolvidos nos pênaltis.

Ao final da simulação, um menu de consultas é aberto com opções como equipe com mais gols marcados, equipe com menos gols sofridos, partidas por fase, entre outras.

---

## OBSERVAÇÕES

- Cada execução gera resultados diferentes por causa da aleatoriedade
- Para simular novamente do zero, apague o arquivo `copa2026.db`, ele é recriado automaticamente no próximo `py copa.py`
- As fases da competição são inseridas tanto no schema.sql quanto pelo Python durante a execução. Isso foi intencional, quem quiser rodar apenas o SQL puro já terá os dados de fases disponíveis, e quem rodar o programa Python também funcionará normalmente. Os dois usam INSERT OR IGNORE, então não há risco de duplicata independente da ordem. Se preferir, pode remover os INSERTs do schema.sql e deixar só no Python, ou remover a chamada inserir_fases() no copa.py e deixar só no SQL, os dois caminhos funcionam.

---

## Exemplos de Entrada e Saída

### Entrada manual (`S`)

```
Deseja inserir os confrontos das oitavas de final? S

Confronto: 1
TIME: Brasil
TIME: Sérvia
Confronto: 2
TIME: França
TIME: Polônia
...
```

### Simulação automática (qualquer outra tecla)

```
Deseja inserir os confrontos das oitavas de final? n

Brasil 3 x 1 Argentina

França 0 x 0 Alemanha
Empate! Pênaltis!
Venceu nos penaltis França

Espanha 2 x 0 Inglaterra
...

Classificados nas Oitavas de Final:
Brasil
França
Espanha
Portugal
Uruguai
México
Japão
Marrocos
...

**********************
Ganhador: ['Brasil']
**********************

Quantidade de partidas por fase:
Oitavas: 8 partidas
Quartas: 4 partidas
Semi: 2 partidas
Final: 1 partidas

Time goleador: Brasil - 9 gols
Time que sofreu menos gols: Espanha - 1 gols
```

### Menu de consultas

```
==============================
      MENU DE CONSULTAS
==============================
1 - Seleção que marcou mais gols
2 - Seleção que sofreu menos gols
3 - Quantidade de partidas por fase
4 - Mostrar campeão
5 - Consultar Seleção
6 - Consultar fase
0 - Sair
==============================
Escolha uma opção: 4

Campeão da Copa:
Brasil
```

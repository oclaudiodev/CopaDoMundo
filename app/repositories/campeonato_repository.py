"""Persistência e consultas do campeonato."""

from dataclasses import dataclass
from typing import Iterable

from app.infrastructure.database import transacao


@dataclass(frozen=True)
class EstatisticaEquipe:
    nome: str
    gols: int


class CampeonatoRepository:
    FASES = ("Oitavas", "Quartas", "Semi", "Final")

    def preparar_fases(self) -> None:
        with transacao() as conexao:
            conexao.executemany("INSERT OR IGNORE INTO fases(nome) VALUES (?)", ((fase,) for fase in self.FASES))

    def salvar_equipes(self, nomes: Iterable[str]) -> None:
        with transacao() as conexao:
            conexao.executemany("INSERT OR IGNORE INTO equipes(nome) VALUES (?)", ((nome,) for nome in nomes))

    def salvar_partida(self, fase: str, equipe1: str, equipe2: str, gols1: int, gols2: int, vencedor: str) -> None:
        with transacao() as conexao:
            ids = {linha["nome"]: linha["id"] for linha in conexao.execute("SELECT id, nome FROM equipes WHERE nome IN (?, ?)", (equipe1, equipe2))}
            fase_linha = conexao.execute("SELECT id FROM fases WHERE nome = ?", (fase,)).fetchone()
            if fase_linha is None or equipe1 not in ids or equipe2 not in ids or vencedor not in ids:
                raise ValueError("Fase ou equipes inválidas para salvar a partida.")
            conexao.execute(
                "INSERT INTO partidas(fase_id, equipe1_id, equipe2_id, gols_equipe1, gols_equipe2, vencedor_id) VALUES (?, ?, ?, ?, ?, ?)",
                (fase_linha["id"], ids[equipe1], ids[equipe2], gols1, gols2, ids[vencedor]),
            )

    def salvar_campeonato(self, campeao: str, vice: str) -> None:
        with transacao() as conexao:
            ids = {linha["nome"]: linha["id"] for linha in conexao.execute("SELECT id, nome FROM equipes WHERE nome IN (?, ?)", (campeao, vice))}
            if campeao not in ids or vice not in ids:
                raise ValueError("Campeão ou vice não cadastrado.")
            conexao.execute("INSERT INTO campeonato(campeao_id, vice_id) VALUES (?, ?)", (ids[campeao], ids[vice]))

    def time_mais_gols(self) -> EstatisticaEquipe | None:
        return self._estatistica("gols_marcados DESC")

    def time_menos_gols_sofridos(self) -> EstatisticaEquipe | None:
        return self._estatistica("gols_sofridos ASC, nome ASC")

    def _estatistica(self, ordenacao: str) -> EstatisticaEquipe | None:
        with transacao() as conexao:
            linha = conexao.execute(f"""WITH desempenho AS (
                SELECT e.nome, p.gols_equipe1 AS gols_marcados, p.gols_equipe2 AS gols_sofridos FROM partidas p JOIN equipes e ON e.id = p.equipe1_id
                UNION ALL
                SELECT e.nome, p.gols_equipe2, p.gols_equipe1 FROM partidas p JOIN equipes e ON e.id = p.equipe2_id
            ) SELECT nome, SUM(gols_marcados) AS gols_marcados, SUM(gols_sofridos) AS gols_sofridos
              FROM desempenho GROUP BY nome ORDER BY {ordenacao} LIMIT 1""").fetchone()
        return EstatisticaEquipe(linha["nome"], linha[1] if "marcados" in ordenacao else linha[2]) if linha else None

    def partidas_por_fase(self) -> list[tuple[str, int]]:
        with transacao() as conexao:
            linhas = conexao.execute("SELECT f.nome, COUNT(p.id) quantidade FROM fases f LEFT JOIN partidas p ON p.fase_id = f.id GROUP BY f.id ORDER BY f.id").fetchall()
        return [(linha["nome"], linha["quantidade"]) for linha in linhas]

    def buscar_campeao(self) -> str | None:
        with transacao() as conexao:
            linha = conexao.execute("SELECT e.nome FROM campeonato c JOIN equipes e ON e.id = c.campeao_id ORDER BY c.id DESC LIMIT 1").fetchone()
        return linha["nome"] if linha else None

    def consultar_equipe(self, nome: str) -> tuple[str, int] | None:
        with transacao() as conexao:
            linha = conexao.execute("SELECT e.nome, COUNT(p.id) partidas FROM equipes e LEFT JOIN partidas p ON e.id = p.equipe1_id OR e.id = p.equipe2_id WHERE e.nome = ? GROUP BY e.id", (nome,)).fetchone()
        return (linha["nome"], linha["partidas"]) if linha else None

    def vencedores_da_fase(self, fase: str) -> list[EstatisticaEquipe]:
        with transacao() as conexao:
            linhas = conexao.execute("""WITH gols AS (
                SELECT equipe1_id equipe_id, gols_equipe1 gols FROM partidas UNION ALL SELECT equipe2_id, gols_equipe2 FROM partidas
            ) SELECT e.nome, COALESCE(SUM(g.gols), 0) gols FROM partidas p JOIN fases f ON f.id = p.fase_id
              JOIN equipes e ON e.id = p.vencedor_id LEFT JOIN gols g ON g.equipe_id = e.id
              WHERE f.nome = ? GROUP BY p.id, e.id""", (fase,)).fetchall()
        return [EstatisticaEquipe(linha["nome"], linha["gols"]) for linha in linhas]

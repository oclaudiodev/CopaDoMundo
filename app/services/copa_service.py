"""Regras de negócio da simulação da Copa."""

from dataclasses import dataclass
from random import Random

from app.repositories.campeonato_repository import CampeonatoRepository
from app.validators.copa_validator import validar_equipes


@dataclass(frozen=True)
class Partida:
    fase: str
    equipe1: str
    equipe2: str
    gols1: int
    gols2: int
    vencedor: str
    decidida_nos_penaltis: bool


@dataclass(frozen=True)
class ResultadoCopa:
    partidas: list[Partida]
    campeao: str
    vice_campeao: str


class CopaService:
    FASES = (("Oitavas", 16), ("Quartas", 8), ("Semi", 4), ("Final", 2))

    def __init__(self, repositorio: CampeonatoRepository, aleatorio: Random | None = None):
        self.repositorio = repositorio
        self.aleatorio = aleatorio or Random()

    def preparar(self) -> None:
        self.repositorio.preparar_fases()

    def simular(self, equipes: list[str]) -> ResultadoCopa:
        classificadas = validar_equipes(equipes)
        self.repositorio.salvar_equipes(classificadas)
        partidas: list[Partida] = []
        for fase, total_esperado in self.FASES:
            if len(classificadas) != total_esperado:
                raise ValueError(f"A fase {fase} exige {total_esperado} equipes.")
            rodada, classificadas = self._simular_fase(fase, classificadas)
            partidas.extend(rodada)
        final = partidas[-1]
        vice = final.equipe2 if final.vencedor == final.equipe1 else final.equipe1
        self.repositorio.salvar_campeonato(final.vencedor, vice)
        return ResultadoCopa(partidas, final.vencedor, vice)

    def _simular_fase(self, fase: str, equipes: list[str]) -> tuple[list[Partida], list[str]]:
        partidas, vencedores = [], []
        for indice in range(0, len(equipes), 2):
            equipe1, equipe2 = equipes[indice], equipes[indice + 1]
            gols1, gols2 = self.aleatorio.randint(0, 5), self.aleatorio.randint(0, 5)
            penaltis = gols1 == gols2
            vencedor = self.aleatorio.choice((equipe1, equipe2)) if penaltis else (equipe1 if gols1 > gols2 else equipe2)
            partida = Partida(fase, equipe1, equipe2, gols1, gols2, vencedor, penaltis)
            self.repositorio.salvar_partida(fase, equipe1, equipe2, gols1, gols2, vencedor)
            partidas.append(partida)
            vencedores.append(vencedor)
        return partidas, vencedores

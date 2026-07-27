"""Interface de linha de comando do simulador."""

from app.repositories.campeonato_repository import CampeonatoRepository
from app.services.copa_service import CopaService, Partida
from app.validators.copa_validator import ErroDeValidacao, validar_fase, validar_opcao_menu


EQUIPES_PADRAO = [
    "Brasil", "Argentina", "França", "Alemanha", "Espanha", "Inglaterra", "Portugal", "Holanda",
    "Itália", "Uruguai", "Colômbia", "México", "Estados Unidos", "Japão", "Marrocos", "Austrália",
]


def ler_equipes() -> list[str]:
    if input("Deseja inserir os confrontos das oitavas de final? [S/n] ").strip().upper() != "S":
        return EQUIPES_PADRAO.copy()
    equipes = []
    for indice in range(16):
        if indice % 2 == 0:
            print(f"\nConfronto {indice // 2 + 1}")
        equipes.append(input("Time: "))
    return equipes


def exibir_partida(partida: Partida) -> None:
    print(f"{partida.equipe1} {partida.gols1} x {partida.gols2} {partida.equipe2}")
    if partida.decidida_nos_penaltis:
        print(f"Empate. {partida.vencedor} venceu nos pênaltis.")


def exibir_resultado(resultado) -> None:
    fase_atual = None
    for partida in resultado.partidas:
        if partida.fase != fase_atual:
            fase_atual = partida.fase
            print(f"\n{'-' * 10} {fase_atual} {'-' * 10}")
        exibir_partida(partida)
    print(f"\nCampeão: {resultado.campeao}\nVice-campeão: {resultado.vice_campeao}")


def menu_consultas(repositorio: CampeonatoRepository) -> None:
    while True:
        print("\n1 - Mais gols | 2 - Menos gols sofridos | 3 - Partidas por fase")
        print("4 - Campeão | 5 - Consultar seleção | 6 - Vencedores da fase | 0 - Sair")
        try:
            opcao = validar_opcao_menu(input("Escolha uma opção: "))
        except ErroDeValidacao as erro:
            print(erro)
            continue
        if opcao == "0":
            return
        if opcao == "1":
            dado = repositorio.time_mais_gols()
            print(f"Time goleador: {dado.nome} - {dado.gols} gols" if dado else "Sem partidas.")
        elif opcao == "2":
            dado = repositorio.time_menos_gols_sofridos()
            print(f"Menos gols sofridos: {dado.nome} - {dado.gols}" if dado else "Sem partidas.")
        elif opcao == "3":
            for fase, quantidade in repositorio.partidas_por_fase():
                print(f"{fase}: {quantidade} partidas")
        elif opcao == "4":
            print(f"Campeão: {repositorio.buscar_campeao() or 'indisponível'}")
        elif opcao == "5":
            equipe = repositorio.consultar_equipe(input("Nome da seleção: ").strip())
            print(f"{equipe[0]}: {equipe[1]} partidas" if equipe else "Seleção não encontrada.")
        elif opcao == "6":
            try:
                fase = validar_fase(input("Fase (Oitavas, Quartas, Semi ou Final): "))
            except ErroDeValidacao as erro:
                print(erro)
                continue
            vencedores = repositorio.vencedores_da_fase(fase)
            print(*[f"{d.nome} - {d.gols} gols" for d in vencedores], sep="\n") if vencedores else print("Nenhum resultado encontrado.")


def executar_interface(repositorio: CampeonatoRepository, servico: CopaService) -> None:
    try:
        resultado = servico.simular(ler_equipes())
    except ValueError as erro:
        print(f"Não foi possível iniciar a simulação: {erro}")
        return
    exibir_resultado(resultado)
    menu_consultas(repositorio)

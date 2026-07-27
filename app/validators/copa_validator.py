"""Validações de entrada da aplicação."""


class ErroDeValidacao(ValueError):
    """Indica que um dado informado pelo usuário não é válido."""


FASES_VALIDAS = ("Oitavas", "Quartas", "Semi", "Final")
OPCOES_MENU_VALIDAS = {"0", "1", "2", "3", "4", "5", "6"}
QUANTIDADE_EQUIPES = 16


def validar_equipes(equipes: list[str]) -> list[str]:
    equipes_normalizadas = [equipe.strip() for equipe in equipes]
    if len(equipes_normalizadas) != QUANTIDADE_EQUIPES:
        raise ErroDeValidacao(f"A Copa eliminatória deve ter exatamente {QUANTIDADE_EQUIPES} equipes.")
    if any(not equipe for equipe in equipes_normalizadas):
        raise ErroDeValidacao("O nome de uma equipe não pode ser vazio.")
    if len({equipe.casefold() for equipe in equipes_normalizadas}) != len(equipes_normalizadas):
        raise ErroDeValidacao("Não é permitido cadastrar equipes repetidas.")
    return equipes_normalizadas


def validar_fase(fase: str) -> str:
    fase_normalizada = fase.strip().title()
    if fase_normalizada not in FASES_VALIDAS:
        raise ErroDeValidacao(f"Fase inválida. Escolha uma destas: {', '.join(FASES_VALIDAS)}.")
    return fase_normalizada


def validar_opcao_menu(opcao: str) -> str:
    opcao_normalizada = opcao.strip()
    if opcao_normalizada not in OPCOES_MENU_VALIDAS:
        raise ErroDeValidacao("Opção inválida. Informe um número de 0 a 6.")
    return opcao_normalizada

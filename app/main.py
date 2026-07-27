"""Ponto de entrada e composição das camadas da aplicação."""

import logging

from app.core.exceptions import ErroDePersistencia
from app.infrastructure.database import BASE_DIR, inicializar_banco
from app.presentation.cli import executar_interface
from app.repositories.campeonato_repository import CampeonatoRepository
from app.services.copa_service import CopaService


def main() -> None:
    logging.basicConfig(filename=BASE_DIR / "copa.log", encoding="utf-8", level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    try:
        inicializar_banco()
        repositorio = CampeonatoRepository()
        servico = CopaService(repositorio)
        servico.preparar()
        executar_interface(repositorio, servico)
    except ErroDePersistencia:
        logging.getLogger(__name__).exception("A aplicação foi interrompida por uma falha de persistência.")
        print("Ocorreu um erro ao acessar o banco de dados. Consulte o arquivo copa.log.")


if __name__ == "__main__":
    main()

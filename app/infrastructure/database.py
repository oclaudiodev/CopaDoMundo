"""Configuração e ciclo de vida da conexão SQLite."""

from contextlib import contextmanager
import logging
from pathlib import Path
import sqlite3

from app.core.exceptions import ErroDePersistencia


BASE_DIR = Path(__file__).resolve().parents[2]
DATABASE_PATH = BASE_DIR / "copa2026.db"
SCHEMA_PATH = Path(__file__).resolve().with_name("schema.sql")
logger = logging.getLogger(__name__)


def conectar() -> sqlite3.Connection:
    """Cria uma conexão configurada para respeitar chaves estrangeiras."""
    try:
        conexao = sqlite3.connect(DATABASE_PATH)
        conexao.row_factory = sqlite3.Row
        conexao.execute("PRAGMA foreign_keys = ON")
        return conexao
    except sqlite3.Error as erro:
        logger.exception("Não foi possível abrir a conexão com o banco de dados.")
        raise ErroDePersistencia("Não foi possível conectar ao banco de dados.") from erro


@contextmanager
def transacao():
    """Fornece uma transação, confirmando ou revertendo automaticamente."""
    conexao = conectar()
    try:
        yield conexao
        conexao.commit()
    except sqlite3.Error as erro:
        conexao.rollback()
        logger.exception("Falha na transação do banco de dados.")
        raise ErroDePersistencia("Não foi possível concluir a operação no banco de dados.") from erro
    except Exception:
        conexao.rollback()
        raise
    finally:
        conexao.close()


def inicializar_banco() -> None:
    """Cria o esquema do banco caso ainda não exista."""
    with transacao() as conexao:
        conexao.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))

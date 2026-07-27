"""Exceções da aplicação."""


class ErroDePersistencia(RuntimeError):
    """Indica uma falha ao acessar ou alterar o banco de dados."""

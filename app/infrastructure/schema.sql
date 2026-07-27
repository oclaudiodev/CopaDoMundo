CREATE TABLE IF NOT EXISTS equipes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS fases (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS partidas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fase_id INTEGER NOT NULL,
    equipe1_id INTEGER NOT NULL,
    equipe2_id INTEGER NOT NULL,
    gols_equipe1 INTEGER NOT NULL CHECK (gols_equipe1 >= 0),
    gols_equipe2 INTEGER NOT NULL CHECK (gols_equipe2 >= 0),
    vencedor_id INTEGER NOT NULL,
    FOREIGN KEY (fase_id) REFERENCES fases(id),
    FOREIGN KEY (equipe1_id) REFERENCES equipes(id),
    FOREIGN KEY (equipe2_id) REFERENCES equipes(id),
    FOREIGN KEY (vencedor_id) REFERENCES equipes(id)
);

CREATE TABLE IF NOT EXISTS campeonato (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    campeao_id INTEGER NOT NULL,
    vice_id INTEGER NOT NULL,
    FOREIGN KEY (campeao_id) REFERENCES equipes(id),
    FOREIGN KEY (vice_id) REFERENCES equipes(id)
);

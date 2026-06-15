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
    gols_equipe1 INTEGER NOT NULL,
    gols_equipe2 INTEGER NOT NULL,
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

INSERT OR IGNORE INTO fases (nome) VALUES ('Oitavas');
INSERT OR IGNORE INTO fases (nome) VALUES ('Quartas');
INSERT OR IGNORE INTO fases (nome) VALUES ('Semi');
INSERT OR IGNORE INTO fases (nome) VALUES ('Final');

-- 1. Seleção que marcou mais gols

--SELECT nome, SUM(gols) AS total_gols
--FROM (
--   SELECT equipes.nome, partidas.gols_equipe1 AS gols
--    FROM partidas
--    JOIN equipes ON partidas.equipe1_id = equipes.id
--    UNION ALL
--    SELECT equipes.nome, partidas.gols_equipe2 AS gols
--    FROM partidas
--    JOIN equipes ON partidas.equipe2_id = equipes.id
--)
--GROUP BY nome
--ORDER BY total_gols DESC
--LIMIT 1;

-- 2. Seleção que sofreu menos gols

--SELECT nome, SUM(gols_sofridos) AS total_gols_sofridos
--FROM (
--    SELECT equipes.nome, partidas.gols_equipe2 AS gols_sofridos
--    FROM partidas
--    JOIN equipes ON partidas.equipe1_id = equipes.id
--    UNION ALL
--    SELECT equipes.nome, partidas.gols_equipe1 AS gols_sofridos
--    FROM partidas
--    JOIN equipes ON partidas.equipe2_id = equipes.id
--)
--GROUP BY nome
--ORDER BY total_gols_sofridos
--LIMIT 1;

-- 3. Partidas por fase

--SELECT fases.nome, COUNT(partidas.id) AS total_partidas
--FROM partidas
--JOIN fases ON partidas.fase_id = fases.id
--GROUP BY fases.nome;

-- 4. Campeão

--SELECT equipes.nome
--FROM campeonato
--JOIN equipes ON campeonato.campeao_id = equipes.id
--ORDER BY campeonato.id DESC
--LIMIT 1;

-- 5. Consultar equipe (nome + partidas disputadas)

--SELECT equipes.nome, COUNT(partidas.id) AS partidas_disputadas
--FROM equipes
--LEFT JOIN partidas
--    ON equipes.id = partidas.equipe1_id
--    OR equipes.id = partidas.equipe2_id
--WHERE equipes.nome = 'Brasil'
--GROUP BY equipes.nome;
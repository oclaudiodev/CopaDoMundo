from database import conectar

def inserir_equipe(nome):
    """
    insere uma equipe no banco de dados
    """
    conection = conectar()
    cursor = conection.cursor()

    cursor.execute(
        "INSERT OR IGNORE INTO equipes(nome) VALUES(?)",
        (nome,)
    )

    conection.commit()
    conection.close()
    
def buscar_id_equipe(nome):
    """
    busca e retorna o ID de uma equipe pelo nome
    """
    conection = conectar()
    cursor = conection.cursor()

    cursor.execute(
        "SELECT id FROM equipes WHERE nome = ?",
        (nome,)
    )

    resultado = cursor.fetchone()

    conection.close()

    if resultado:
        return resultado[0]

    return None

def salvar_partida(
    fase,
    equipe1,
    equipe2,
    gols1,
    gols2,
    vencedor
):
    """
    salva uma partida no banco de dados com
    os times gols e vencedor
    """
    fase_id = buscar_id_fase(fase)

    equipe1_id = buscar_id_equipe(equipe1)
    equipe2_id = buscar_id_equipe(equipe2)
    vencedor_id = buscar_id_equipe(vencedor)
    conection = conectar()
    cursor = conection.cursor()

    cursor.execute("""
        INSERT INTO partidas(
            fase_id,
            equipe1_id,
            equipe2_id,
            gols_equipe1,
            gols_equipe2,
            vencedor_id
        )
        VALUES(?,?,?,?,?,?)
    """, (
        fase_id,
        equipe1_id,
        equipe2_id,
        gols1,
        gols2,
        vencedor_id
    ))

    conection.commit()
    conection.close()
    
def inserir_fases():
    """
    insere as fases da competição no banco de dados
    """
    conection = conectar()
    cursor = conection.cursor()

    fases = [
        "Oitavas",
        "Quartas",
        "Semi",
        "Final"
    ]

    for fase in fases:
        cursor.execute(
            "INSERT OR IGNORE INTO fases(nome) VALUES(?)",
            (fase,)
        )

    conection.commit()
    conection.close()
    
def buscar_id_fase(nome):
    """
    busca e retorna o id de uma fase pelo nome.
    """
    conection = conectar()
    cursor = conection.cursor()

    cursor.execute(
        "SELECT id FROM fases WHERE nome = ?",
        (nome,)
    )

    resultado = cursor.fetchone()

    conection.close()

    if resultado:
        return resultado[0]

    return None


def salvar_campeonato(campeao, vice):
    """
    salva o campeão e o vice-campeão da copa
    """
    conection = conectar()
    cursor = conection.cursor()

    campeao_id = buscar_id_equipe(campeao)
    vice_id = buscar_id_equipe(vice)

    cursor.execute("""
        INSERT INTO campeonato(
            campeao_id,
            vice_id
        )
        VALUES (?, ?)
    """, (
        campeao_id,
        vice_id
    ))

    conection.commit()
    conection.close()
    
def timeMaisGosl():
    """
    retorna o time que marcou mais gols na copa.
    """
    conection = conectar()
    cursor = conection.cursor()

    cursor.execute("""
        SELECT nome, SUM(gols) AS total_gols
        FROM (
            SELECT equipes.nome, partidas.gols_equipe1 AS gols
            FROM partidas
            JOIN equipes
                ON partidas.equipe1_id = equipes.id

            UNION ALL

            SELECT equipes.nome, partidas.gols_equipe2 AS gols
            FROM partidas
            JOIN equipes
                ON partidas.equipe2_id = equipes.id
        )
        GROUP BY nome
        ORDER BY total_gols DESC
        LIMIT 1
    """)

    resultado = cursor.fetchone()

    conection.close()

    return resultado

def timeMenosGols():
    """
    retorna o time que sofreu menos gols na copa.
    """
    conection = conectar()
    cursor = conection.cursor()

    cursor.execute("""
        SELECT nome, SUM(gols_sofridos) AS total_gols_sofridos
        FROM (
            SELECT equipes.nome, partidas.gols_equipe2 AS gols_sofridos
            FROM partidas
            JOIN equipes
                ON partidas.equipe1_id = equipes.id

            UNION ALL

            SELECT equipes.nome, partidas.gols_equipe1 AS gols_sofridos
            FROM partidas
            JOIN equipes
                ON partidas.equipe2_id = equipes.id
        )
        GROUP BY nome
        ORDER BY total_gols_sofridos
        LIMIT 1
    """)

    resultado = cursor.fetchone()

    conection.close()

    return resultado

def partidas_por_fase():
    """
    retorna a quantidade de partidas disputadas em cada fase
    """
    conection = conectar()
    cursor = conection.cursor()

    cursor.execute("""
        SELECT
            fases.nome,
            COUNT(partidas.id)
        FROM partidas
        JOIN fases
            ON partidas.fase_id = fases.id
        GROUP BY fases.nome
    """)

    resultado = cursor.fetchall()

    conection.close()

    return resultado

def buscar_campeao():
    """
    retorna o nome do campeão da copa
    """
    conection = conectar()
    cursor = conection.cursor()

    cursor.execute("""
        SELECT equipes.nome
        FROM campeonato
        JOIN equipes
            ON campeonato.campeao_id = equipes.id
        ORDER BY campeonato.id DESC
        LIMIT 1
    """)

    resultado = cursor.fetchone()

    conection.close()

    return resultado

def consultar_equipe(nome):
    """
    consulta uma equipe e retorna seu nome e
    quantidade de partidas disputadas.
    """
    conection = conectar()
    cursor = conection.cursor()

    cursor.execute("""
        SELECT
            equipes.nome,
            COUNT(partidas.id)
        FROM equipes
        LEFT JOIN partidas
            ON equipes.id = partidas.equipe1_id
            OR equipes.id = partidas.equipe2_id
        WHERE equipes.nome = ?
        GROUP BY equipes.nome
    """, (nome,))

    resultado = cursor.fetchone()

    conection.close()

    return resultado


def consultar_fase(nome_fase):
    """
    retorna os vencedores da fase e os gols marcados.
    """
    conection = conectar()
    cursor = conection.cursor()

    cursor.execute("""
        SELECT
            equipes.nome,

            (
                SELECT SUM(gols)
                FROM (
                    SELECT partidas.gols_equipe1 AS gols
                    FROM partidas
                    WHERE partidas.equipe1_id = equipes.id

                    UNION ALL

                    SELECT partidas.gols_equipe2 AS gols
                    FROM partidas
                    WHERE partidas.equipe2_id = equipes.id
                )
            ) AS total_gols

        FROM partidas

        JOIN equipes
            ON partidas.vencedor_id = equipes.id

        JOIN fases
            ON partidas.fase_id = fases.id

        WHERE fases.nome = ?
    """, (nome_fase,))

    resultado = cursor.fetchall()

    conection.close()

    return resultado
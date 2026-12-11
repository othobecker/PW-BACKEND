import sqlite3

BANCO = "games.db"

def conectar():
    con = sqlite3.connect(BANCO)
    con.row_factory = sqlite3.Row
    return con

def criar_tabela():
    con = conectar()
    con.execute("""
        CREATE TABLE IF NOT EXISTS games (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            genero TEXT NOT NULL,
            plataforma TEXT NOT NULL,
            nota REAL NOT NULL
        )
    """)
    con.commit()
    con.close()

def inserir(nome, genero, plataforma, nota):
    con = conectar()
    con.execute(
        "INSERT INTO games (nome, genero, plataforma, nota) VALUES (?, ?, ?, ?)",
        (nome, genero, plataforma, nota)
    )
    con.commit()
    con.close()

def listar_todos():
    con = conectar()
    games = con.execute("SELECT * FROM games ORDER BY nota DESC, nome ASC").fetchall()
    con.close()
    return games

def pesquisar(termo):
    con = conectar()
    games = con.execute(
        """
        SELECT * FROM games 
        WHERE nome LIKE ? OR plataforma LIKE ? OR genero LIKE ?
        ORDER BY nota DESC
        """,
        (f"%{termo}%", f"%{termo}%", f"%{termo}%")
    ).fetchall()
    con.close()
    return games

def buscar_por_id(id):
    with conectar() as con:
        return con.execute(
            "SELECT * FROM games WHERE id = ?", (id,)
        ).fetchone()
def atualizar(id, nome, genero, plataforma, nota):
    with conectar() as con:
        con.execute(
            """UPDATE games SET nome = ?, genero = ?, plataforma = ?, nota = ? WHERE id = ?""",
            (nome, genero, plataforma, nota, id),)
def excluir(id):
    with conectar() as con:
        con.execute("DELETE FROM games WHERE id = ?", (id))
def filtrar(termo="", genero="", plataforma="", ordem="nota_desc"):
    consulta = """
        SELECT * FROM games WHERE nome LIKE ? AND (? = '' OR GENERO = ?) AND (? = '' OR plataforma = ?)"""
    parametros = [
        f"%{termo}%",
        genero, genero,
        plataforma, plataforma,
    ]

    # A ordenação é escolhida entre opções fixas, nunca diretamente pelo usuário.
    ordenacoes = {
        "nota_desc": "nota DESC, nome ASC",
        "nota_asc": "nota ASC, nome ASC",
        "nome_asc": "nome COLLATE NOCASE ASC",
        "nome_desc": "nome COLLATE NOCASE DESC",
    }
    order_by = ordenacoes.get(ordem, ordenacoes["nota_desc"])

    with conectar() as con:
        return con.execute(
            consulta + f" ORDER BY {order_by}", parametros
        ).fetchall()
    
def listar_genero():
    with conectar() as con:
        rows = con.execute(
            "SELECT DISTINCT genero FROM games ORDER BY genero"
        ).fetchall()
        return [row["genero"] for row in rows]

def listar_plataformas():
    with conectar() as con:
        rows = con.execute(
            "SELECT DISTINCT plataforma FROM games ORDER BY plataforma"
        ).fetchall()
        return [row["plataforma"] for row in rows]
    
def inserir_dados_exemplo():
    with conectar() as con:
        quantidade = con.execute("SELECT COUNT(*) FROM games").fetchone()[0]
        if quantidade == 0:
            exemplos = [
                ("The Witcher 3", "RPG / Mundo Aberto", "PC", 9.8),
                ("God of War Ragnarök", "Ação / Aventura", "PlayStation", 9.5),
                ("Minecraft", "Sandbox / Sobrevivência", "Multiplataforma", 9.2),
                ("Forza Horizon 5", "Esportes / Corrida", "Xbox", 8.9),
                ("Valorant", "FPS / Tiro", "PC", 8.5),
                ("Stardew Valley", "Simulação", "PC", 9.0)
            ]
            con.executemany(
                """INSERT INTO games (nome, genero, plataforma, nota) VALUES (?, ?, ?, ?)""",
                exemplos,
            )

if __name__ == "__main__":
    criar_tabela()
    inserir_dados_exemplo()
    print(f"Banco preparado em: {BANCO}")
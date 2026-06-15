import sqlite3

def conectar():
    conection = sqlite3.connect("copa2026.db")
    return conection
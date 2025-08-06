import sqlite3
import os

DB_NAME = "centralnuclear.db"

def conectar():
    return sqlite3.connect(DB_NAME)

def inicializar_bd():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS lecturas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo_sensor TEXT NOT NULL,
            valor REAL NOT NULL,
            fecha_hora TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alertas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo_sensor TEXT NOT NULL,
            valor REAL NOT NULL,
            descripcion TEXT NOT NULL,
            fecha_hora TEXT NOT NULL
        )
    """)

    conexion.commit()
    conexion.close()

def insertar_lectura(tipo_sensor, valor, fecha_hora):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO lecturas (tipo_sensor, valor, fecha_hora) VALUES (?, ?, ?)",
        (tipo_sensor, valor, fecha_hora)
    )
    conexion.commit()
    conexion.close()

def insertar_alerta(tipo_sensor, valor, descripcion, fecha_hora):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO alertas (tipo_sensor, valor, descripcion, fecha_hora) VALUES (?, ?, ?, ?)",
        (tipo_sensor, valor, descripcion, fecha_hora)
    )
    conexion.commit()
    conexion.close()

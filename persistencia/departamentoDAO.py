# persistencia/departamento_dao.py
# SQL CRUD + consultas para departamento (MySQL).

from typing import List, Optional, Tuple
from persistencia.conexion import get_connection
from dominio.departamento import Departamento
import mysql.connector

class DepartamentoDAO:
    def crear(self, d: Departamento) -> int:
        # INSERT y retorna id autogenerado
        sql = "INSERT INTO departamento (nombre, id_tipo_departamento) VALUES (%s, %s)"
        con = get_connection()
        try:
            with con.cursor() as cur:
                cur.execute(sql, (d.nombre.strip(), d.id_tipo_departamento))
                con.commit()
                return cur.lastrowid
        except Exception:
            con.rollback(); raise
        finally:
            con.close()

    def obtener(self, id_dep: int) -> Optional[Departamento]:
        # SELECT por PK
        sql = "SELECT id_departamento, nombre, id_tipo_departamento FROM departamento WHERE id_departamento=%s"
        con = get_connection()
        try:
            with con.cursor() as cur:
                cur.execute(sql, (id_dep,))
                r = cur.fetchone()
                return Departamento(*r) if r else None
        finally:
            con.close()

    def listar(self) -> List[Departamento]:
        # SELECT sin JOIN (listado simple)
        sql = "SELECT id_departamento, nombre, id_tipo_departamento FROM departamento ORDER BY nombre"
        con = get_connection()
        try:
            with con.cursor() as cur:
                cur.execute(sql)
                return [Departamento(*row) for row in cur.fetchall()]
        finally:
            con.close()

    def listar_con_tipo(self) -> List[Tuple[int, str, int, str]]:
        # SELECT con JOIN para mostrar el nombre del tipo
        sql = """
        SELECT d.id_departamento, d.nombre, d.id_tipo_departamento, td.nombre AS tipo_nombre
        FROM departamento d
        JOIN tipo_departamento td ON td.id_tipo_departamento = d.id_tipo_departamento
        ORDER BY d.nombre
        """
        con = get_connection()
        try:
            with con.cursor() as cur:
                cur.execute(sql)
                return cur.fetchall()  # [(id_dep, dep, id_tipo, tipo_nombre)]
        finally:
            con.close()

    def buscar_por_nombre(self, texto: str) -> List[Departamento]:
        # LIKE %texto% (búsqueda parcial)
        sql = "SELECT id_departamento, nombre, id_tipo_departamento FROM departamento WHERE nombre LIKE %s ORDER BY nombre"
        con = get_connection()
        try:
            with con.cursor() as cur:
                cur.execute(sql, (f"%{texto.strip()}%",))
                return [Departamento(*row) for row in cur.fetchall()]
        finally:
            con.close()

    def listar_por_tipo(self, id_tipo: int) -> List[Departamento]:
        # Filtro por FK exacta
        sql = "SELECT id_departamento, nombre, id_tipo_departamento FROM departamento WHERE id_tipo_departamento=%s ORDER BY nombre"
        con = get_connection()
        try:
            with con.cursor() as cur:
                cur.execute(sql, (id_tipo,))
                return [Departamento(*row) for row in cur.fetchall()]
        finally:
            con.close()

    def actualizar(self, d: Departamento) -> bool:
        # UPDATE por PK
        sql = "UPDATE departamento SET nombre=%s, id_tipo_departamento=%s WHERE id_departamento=%s"
        con = get_connection()
        try:
            with con.cursor() as cur:
                cur.execute(sql, (d.nombre.strip(), d.id_tipo_departamento, d.id_departamento))
                con.commit()
                return cur.rowcount > 0
        except Exception:
            con.rollback(); raise
        finally:
            con.close()

    def eliminar(self, id_dep: int) -> bool:
        # DELETE por PK (manejo de FKs)
        sql = "DELETE FROM departamento WHERE id_departamento=%s"
        con = get_connection()
        try:
            with con.cursor() as cur:
                cur.execute(sql, (id_dep,))
                con.commit()
                return cur.rowcount > 0
        except mysql.connector.errors.IntegrityError as e:
            con.rollback()
            raise ValueError("No se puede eliminar: hay registros que dependen de este departamento.") from e
        finally:
            con.close()

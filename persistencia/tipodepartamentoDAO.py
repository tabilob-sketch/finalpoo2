
# SQL CRUD para el catálogo tipo_departamento (MySQL).

from typing import List, Optional
from persistencia.conexion import get_connection
from dominio.tipodepartamento import TipoDepartamento
import mysql.connector

class TipoDepartamentoDAO:
    def crear(self, t: TipoDepartamento) -> int:
        # INSERT y retorna el id generado
        sql = "INSERT INTO tipo_departamento (nombre) VALUES (%s)"
        con = get_connection()
        try:
            with con.cursor() as cur:
                cur.execute(sql, (t.nombre.strip(),))
                con.commit()
                return cur.lastrowid
        except Exception:
            con.rollback(); raise
        finally:
            con.close()

    def listar(self) -> List[TipoDepartamento]:
        # SELECT ordenado
        sql = "SELECT id_tipo_departamento, nombre FROM tipo_departamento ORDER BY nombre"
        con = get_connection()
        try:
            with con.cursor() as cur:
                cur.execute(sql)
                return [TipoDepartamento(*r) for r in cur.fetchall()]
        finally:
            con.close()

    def obtener(self, id_tipo: int) -> Optional[TipoDepartamento]:
        # SELECT por PK
        sql = "SELECT id_tipo_departamento, nombre FROM tipo_departamento WHERE id_tipo_departamento=%s"
        con = get_connection()
        try:
            with con.cursor() as cur:
                cur.execute(sql, (id_tipo,))
                r = cur.fetchone()
                return TipoDepartamento(*r) if r else None
        finally:
            con.close()

    def actualizar(self, t: TipoDepartamento) -> bool:
        # UPDATE por PK
        sql = "UPDATE tipo_departamento SET nombre=%s WHERE id_tipo_departamento=%s"
        con = get_connection()
        try:
            with con.cursor() as cur:
                cur.execute(sql, (t.nombre.strip(), t.id_tipo_departamento))
                con.commit()
                return cur.rowcount > 0
        except Exception:
            con.rollback(); raise
        finally:
            con.close()

    def eliminar(self, id_tipo: int) -> bool:
        # DELETE por PK (si hay FKs, lanza IntegrityError)
        sql = "DELETE FROM tipo_departamento WHERE id_tipo_departamento=%s"
        con = get_connection()
        try:
            with con.cursor() as cur:
                cur.execute(sql, (id_tipo,))
                con.commit()
                return cur.rowcount > 0
        except mysql.connector.errors.IntegrityError as e:
            con.rollback()
            raise ValueError("No se puede eliminar: hay departamentos que usan este tipo.") from e
        finally:
            con.close()

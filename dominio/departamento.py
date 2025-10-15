# dominio/departamento.py
# Modelo simple que representa una fila de departamento.

from typing import Optional

class Departamento:
    def __init__(self, id_departamento: Optional[int], nombre: str, id_tipo_departamento: int) -> None:
        # id_departamento: None antes de insertar (lo genera MySQL)
        self.id_departamento = id_departamento
        self.nombre = nombre
        # id_tipo_departamento: FK a tipo_departamento.id_tipo_departamento
        self.id_tipo_departamento = id_tipo_departamento

    def __str__(self) -> str:
        return f"[{self.id_departamento}] {self.nombre} (tipo={self.id_tipo_departamento})"

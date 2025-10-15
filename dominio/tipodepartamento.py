# dominio/tipodepartamento.py
# Modelo simple que representa una fila de tipo_departamento.

from typing import Optional

class TipoDepartamento:
    def __init__(self, id_tipo_departamento: Optional[int], nombre: str) -> None:
        # id_tipo_departamento: None antes de insertar (lo genera MySQL)
        self.id_tipo_departamento = id_tipo_departamento
        self.nombre = nombre

    def __str__(self) -> str:
        # Útil para prints/logs
        return f"[{self.id_tipo_departamento}] {self.nombre}"

# aplicacion/gestiondepartamento.py
# Reglas/validaciones simples y orquestación del DAO de departamentos.

from dominio.departamento import Departamento
from persistencia.departamentoDAO import DepartamentoDAO

class GestionDepartamento:
    def __init__(self):
        self.dao = DepartamentoDAO()

    def crear(self, nombre: str, id_tipo: int) -> int:
        # Valida datos mínimos
        nombre = (nombre or "").strip()
        if len(nombre) < 3:
            raise ValueError("El nombre debe tener al menos 3 caracteres.")
        if int(id_tipo) <= 0:
            raise ValueError("ID de tipo invalido.")
        return self.dao.crear(Departamento(None, nombre, int(id_tipo)))

    # Passthrough a DAO
    def obtener(self, id_dep: int): return self.dao.obtener(int(id_dep))
    def listar(self): return self.dao.listar()
    def listar_con_tipo(self): return self.dao.listar_con_tipo()
    def buscar_por_nombre(self, texto: str): return self.dao.buscar_por_nombre(texto or "")
    def listar_por_tipo(self, id_tipo: int): return self.dao.listar_por_tipo(int(id_tipo))
    def editar(self, id_dep: int, nombre: str, id_tipo: int) -> bool:
        return self.dao.actualizar(Departamento(int(id_dep), (nombre or "").strip(), int(id_tipo)))
    def eliminar(self, id_dep: int) -> bool: return self.dao.eliminar(int(id_dep))

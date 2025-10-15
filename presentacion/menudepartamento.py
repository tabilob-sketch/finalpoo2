# presentacion/menudepartamento.py
# Menú CRUD + búsquedas para 'departamento'.

from aplicacion.gestiondepartamento import GestionDepartamento

def _leer_int(msg: str) -> int:
    while True:
        v = input(msg).strip()
        if v.isdigit(): return int(v)
        print("Ingrese un numero valido.")

def menu_departamento():
    svc = GestionDepartamento()
    while True:
        print("\n=== Departamento ===")
        print("1) Crear  2) Listar (con tipo)  3) Buscar por nombre")
        print("4) Listar por tipo  5) Editar  6) Eliminar  0) Volver")
        op = input("> ").strip()

        if op == "1":  # Crear
            try:
                new_id = svc.crear(input("Nombre: "), _leer_int("ID Tipo Departamento: "))
                print(f"Creado con id {new_id}")
            except Exception as e:
                print("Error:", e)

        elif op == "2":  # Listar con JOIN
            filas = svc.listar_con_tipo()
            if not filas: print("(sin departamentos)")
            for (id_dep, nom, id_tipo, tipo_nom) in filas:
                print(f"[{id_dep}] {nom}  | tipo={id_tipo} ({tipo_nom})")

        elif op == "3":  # Buscar por LIKE
            deps = svc.buscar_por_nombre(input("Nombre contiene: "))
            if not deps: print("(sin resultados)")
            for d in deps:
                print(f"[{d.id_departamento}] {d.nombre}  | tipo={d.id_tipo_departamento}")

        elif op == "4":  # Filtrar por FK
            deps = svc.listar_por_tipo(_leer_int("ID Tipo Departamento: "))
            if not deps: print("(sin resultados)")
            for d in deps: print(f"[{d.id_departamento}] {d.nombre}")

        elif op == "5":  # Editar
            try:
                ok = svc.editar(_leer_int("ID a editar: "), input("Nuevo nombre: "), _leer_int("Nuevo id_tipo_departamento: "))
                print("Actualizado" if ok else "No se encontro")
            except Exception as e:
                print("Error:", e)

        elif op == "6":  # Eliminar
            try:
                ok = svc.eliminar(_leer_int("ID a eliminar: "))
                print("Eliminado" if ok else "No se encontro")
            except Exception as e:
                print("Error:", e)

        elif op == "0":
            break
        else:
            print("Opcion invalida")

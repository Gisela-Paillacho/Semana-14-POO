from modelos.visitante import Visitante

class VisitaServicio:
    def __init__(self):
        self._visitantes = []

    def registrar_visitante(self, cedula, nombre, motivo):
        # Validar duplicados por cédula
        for v in self._visitantes:
            if v.cedula == cedula:
                return False

        visitante = Visitante(cedula, nombre, motivo)
        self._visitantes.append(visitante)
        return True

    def eliminar_visitante(self, cedula):
        for v in self._visitantes:
            if v.cedula == cedula:
                self._visitantes.remove(v)
                return True
        return False

    def obtener_visitantes(self):
        return self._visitantes
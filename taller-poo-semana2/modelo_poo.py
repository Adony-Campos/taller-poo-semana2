class Estudiante:
    

    def __init__(self, nombre, carrera, nivel):
    
        self.nombre = nombre
        self.carrera = carrera
        self.nivel = nivel
        self.matriculado = False

    
    def matricular(self):
        self.matriculado = True
        print(f"{self.nombre} ha completado su matrícula en {self.carrera}.")

    
    def mostrar_resumen(self):
        estado = "Matriculado" if self.matriculado else "Pendiente de matrícula"
        print(f"Estudiante: {self.nombre} | Carrera: {self.carrera} | Nivel: {self.nivel} | Estado: {estado}")



estudiante_1 = Estudiante("Camila Pérez", "Tecnología de la Información", "Primer nivel")
estudiante_2 = Estudiante("Mateo López", "Tecnología de la Información", "Segundo nivel")

estudiante_1.mostrar_resumen()
estudiante_1.matricular()
estudiante_1.mostrar_resumen()

print("-" * 45)

estudiante_2.mostrar_resumen()
estudiante_2.matricular()
#Sistema para lista de algoritmos sección 2
#Estudiante
"""
    Atributos
    - ci
    - name
    - age
"""

from estudiante import Estudiante

def main():
    est1 = Estudiante("300000", "Mario", 24)
    est2 = Estudiante("290000", "Daniel", 25)
    est3 = Estudiante("280000", "Andrea", 24)

    est1.cumple()

    # est1 = Estudiante("300000", "Mario", 24)
    # est2 = Estudiante("290000", "Daniel", 25)
    # est3 = Estudiante("280000", "Andrea", 24)

    # print(est1.name)
    # print(est2.name)
    # print(est3.name)

    estudiantes = [
        Estudiante("300000", "Mario", 24),
        Estudiante("290000", "Daniel", 25),
        Estudiante("280000", "Andrea", 23),
        Estudiante("270000", "Jean", 26),
        Estudiante("260000", "Maria", 21)
    ]

    max_est = estudiantes[0]

    for i in estudiantes[1:]:
        if i.age > max_est.age:
            max_est = i
    
    print(max_est)

main()
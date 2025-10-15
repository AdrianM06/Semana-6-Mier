class Persona:

    def __init__(self, name, age, ci):
        self.name = name
        self.age = age
        self.ci = ci
    
    def mostar(self):
        print(f"{self.name}, {self.age}, {self.ci}")
    
    def es_mayor_de_edad(self, persona):
        mayor_edad = "Es mayor de edad"
        menor_edad = "Es menor de edad"
        if persona.age >= 18:
            return mayor_edad
        else:
            return menor_edad
        
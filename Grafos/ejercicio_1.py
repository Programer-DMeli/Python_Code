''' Primer Ejercicio Básico de Grafos
Vamos a construir una red social diminuta con 3 personas: Ana, Beto y Carla.
- Ana es amiga de Beto.
- Beto es amigo de Carla.
- Ana y Carla aún no se conocen.'''

'''La forma más común de representarlo en Python es usando un diccionario de listas (llamado lista de adyacencia).
Nodos o Vertices --> Claves del diccionario
            - Los nodos son las personas de la red social.
Aristas o Conexiones --> Listas de cada clave del diccionario
            - Las aristas son las relaciones de amistad entre las personas de la red social.

'''

red_social = { 
    "Ana": ["Beto"],
    "Beto": ["Ana", "Carla"],
    "Carla": ["Beto"]
}

#Traducimos ese codigo a un grafo usando la logica de Programacion orientada a objetos.

class GrafoBasico:
    def __init__(self):
        #Creamos la estructura bacia del Grfo
        self.grafo = {}

    def agregar_personas(self, persona):
        #agregamos una persona al grafo si no existe aun
        if persona not in self.grafo:
            self.grafo[persona] = []

    def conectar_amistades(self, persona1, persona2):
        #Conectamos a dos personas en el grafo si ambas estan agregadas en la red


        self.agregar_personas(persona1)
        self.agregar_personas(persona2)

        #Conectamos a persona1 con persona2
        if persona2 not in self.grafo[persona1]:
            self.grafo[persona1].append(persona2)
        #Conectamos a persona2 con persona1
        if persona1 not in self.grafo[persona2]:
            self.grafo[persona2].append(persona1)

    def mostrar_amigos(self, persona):
        #Mostramos los amigos de una persona
        if persona in self.grafo:
            return self.grafo[persona]
        else:
            return f"{persona} no está en la red social."

    #Metodo para obtener todas las aristas del grafo
    def obtener_red(self):
        aristas = []
        for persona in self.grafo:
            for amigo in self.grafo[persona]:

                if (amigo, persona) not in aristas:
                    aristas.append((persona, amigo))
        return aristas


    #Mostramos la conexion de la red
    def imprimir_red(self):
        print("----------------")
        print("Red_Social:")
        print("-----------")
        for persona, amigos in self.grafo.items():
            if amigos:
                print(f"{persona} ----> {', '.join(amigos)}")
            else:
                print(f"{persona} no tiene amigos en la red social.")

#Llamamos a la clase para crear el grafo de la red

red_social_grafo = GrafoBasico()
#Agregamos las personas y sus amistades
red_social_grafo.conectar_amistades("Ana", "Beto")
red_social_grafo.conectar_amistades("Beto", "Carla")
red_social_grafo.agregar_personas("Jose")  # Agregamos a Jose sin amigos


#Imprimimos los datos
print("Amigos de Ana:", red_social_grafo.mostrar_amigos("Ana"))
print("Amigos de Beto:", red_social_grafo.mostrar_amigos("Beto"))

#Imprimimos la conexion de la red
red_social_grafo.imprimir_red()

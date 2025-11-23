#Ejemplo 3: Árbol para representar un sistema de archivos (carpetas y archivos)

#Este ejemplo simula cómo funciona un árbol de directorios.


class Nodo:
    def __init__(self, nombre, tipo):
        self.nombre = nombre      # nombre del archivo o carpeta
        self.tipo = tipo          # "carpeta" o "archivo"
        self.hijos = []           # hijos (solo si es carpeta)

    def agregar(self, nodo):
        if self.tipo == "carpeta":
            self.hijos.append(nodo)
        else:
            print("No puedes agregar elementos dentro de un archivo.")

def mostrar_arbol(nodo, nivel=0):
    prefijo = "  " * nivel
    print(f"{prefijo}|-- {nodo.nombre} ({nodo.tipo})")
    for hijo in nodo.hijos:
        mostrar_arbol(hijo, nivel + 1)

# Ejemplo de uso
root = Nodo("root", "carpeta")
docs = Nodo("Documentos", "carpeta")
pics = Nodo("Imágenes", "carpeta")
file1 = Nodo("cv.pdf", "archivo")
file2 = Nodo("foto.png", "archivo")

root.agregar(docs)
root.agregar(pics)
docs.agregar(file1)
pics.agregar(file2)

mostrar_arbol(root)

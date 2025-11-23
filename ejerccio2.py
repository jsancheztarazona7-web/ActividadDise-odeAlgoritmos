#Ejemplo 4: Árbol como estructura para evaluar expresiones matemáticas

#Este ejemplo usa un árbol de expresión para calcular operaciones como:
#(3 + 5) * (2 - 1)

class Nodo:
    def __init__(self, valor, izq=None, der=None):
        self.valor = valor
        self.izq = izq
        self.der = der

def evaluar(nodo):
    if nodo.valor == '+':
        return evaluar(nodo.izq) + evaluar(nodo.der)
    elif nodo.valor == '-':
        return evaluar(nodo.izq) - evaluar(nodo.der)
    elif nodo.valor == '*':
        return evaluar(nodo.izq) * evaluar(nodo.der)
    elif nodo.valor == '/':
        return evaluar(nodo.izq) / evaluar(nodo.der)
    else:
        return nodo.valor  # número

# Árbol para (3 + 5) * (2 - 1)
arbol = Nodo('*',
    Nodo('+', Nodo(3), Nodo(5)),
    Nodo('-', Nodo(2), Nodo(1))
)

print("Resultado:", evaluar(arbol))

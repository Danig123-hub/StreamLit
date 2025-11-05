import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
def saludar(nombre):
    return f"Hola, {nombre}!"
def sumar(a, b):
    return a + b
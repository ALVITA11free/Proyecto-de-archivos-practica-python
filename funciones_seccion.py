 # FUNCIONES DEL PUNTO 3------------------------------------------------------------------------------------------------
import funciones as fun

lista_ruta = fun.lista_ruta
usu = fun.usu
nombre = ""
ruta_nota = "secciones/" + lista_ruta[usu] #toma la ruta de secciones, y lista ruta es la ruta actual que usu toma.
archivo_actual = fun.actualizar_lista(ruta_nota)

def listar_nota():
 for i, e in enumerate(archivo_actual):
   if not archivo_actual:
    input("No hay ningun elemento en la lista... " \
    "ENTER para continuar")
    
   else:
    fun.limpiar_pantalla()
    print(f"{i}: {e}")
 input("continuar...")
    
def agregar_nota():
    nombre = input("Agrega un nombre: ")
    with open(ruta_nota+"/"+nombre +".txt", "x") as archivo:
     archivo.write("Primer contenido")

def buscar_nota():
  listar_nota()
  usu_buscar = int(input("selecciona un archivo: "))
  
  print()
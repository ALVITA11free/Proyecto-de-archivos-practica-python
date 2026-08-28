
# crear carpetas(secciones)
import os
import shutil
import webbrowser

def limpiar_pantalla():

    os.system('cls' if os.name == 'nt' else 'clear')

usu = 0
ruta = "secciones/"

def actualizar_lista(archivos):
 return sorted(os.listdir(archivos))
lista_ruta = actualizar_lista(ruta)


def crear_seccion():
      print ("--CREAR SECCION--")
     
      while True:
            usu = input("Dale nombre a tu seccion -> ")
            ruta = "secciones/" + usu
            
            try:
                  limpiar_pantalla()
                   # crea los archivos dentro de una ruta especifica
                  os.makedirs(ruta, exist_ok = True)
                  listar_seccion()
                  print("seccion creado correctamente.")
               
                  break
            except OSError:
                  print("Archivo ya creado, vuelve a intentarlo")
                 
                  continue

def listar_seccion():

     for i, e in enumerate(lista_ruta):
          
      if not lista_ruta:
       input("No hay ningun elemento en la lista... " \
       "ENTER para continuar")
      else:
       print(f"{i}: {e} ")
                   
def eliminar_seccion():
 
 lista_ruta = actualizar_lista(ruta)

 for i, e in enumerate(lista_ruta):
  print(f"{i}: {e} ")
 valor =  int(input("\n Escoge el elemento que deseas eleminar: "))
 print(lista_ruta)

 for i in range(len(lista_ruta)):
   
   if valor == i:
    try:
     ruta_directorio = "secciones/" + lista_ruta[valor] #no funciona.. el index se desborda
     shutil.rmtree(ruta_directorio)
     print(f"eliminado: {ruta_directorio}")
     input("continuar...")

    except:
     url = "https://allthingsd.com/files/2012/12/technical_difficulties.jpg"
     webbrowser.open(url)
     print("No se ha podido eliminar el archivo... -.-")

def entrar_seccion():
     actualizar_lista(ruta)
     listar_seccion()

     usu = int(input("escoge la seccion a la que quieres entrar: "))
     
     return usu     
     
def menu_seccion():
     import funciones_seccion as sec
     usu_menu = entrar_seccion()

     while True:
          print("1. Agregar nota\n" 
                    "2. Ver notas\n" 
                    "3. Buscar nota\n" 
                    "4. Editar nota\n" 
                    "5. Eliminar nota\n" 
                    "6. Vaciar sección\n" 
                    "7. salir seccion\n")
          
          ruta_actualizada = "secciones/" + lista_ruta[usu_menu]

          print(f"ruta: {ruta_actualizada}")
          usu_seccion = int(input("que deseas hacer?: "))

          match usu_seccion:
               case 1:
                    sec.agregar_nota()
               case 2:
                    sec.listar_nota()
               case 3:
                    pass
               case 4:
                    pass
               case 5:
                    pass
               case 6:
                    pass
               case 7:
                    break
          
def renombrar_seccion():
      
     print("--RENOMBRA LA SECCION--")
     listar_seccion()
     actualizar_lista(ruta)
      
     try:
          usu = int(input("escoge la seccion a la que quieres renombrar: "))
     
     except ValueError:
           print("Ups... debe ser un numero...")
           print("vuelve a intentarlo..."
               "\n")
           renombrar_seccion()

     print(lista_ruta[usu])

     ruta_actual= "secciones/" + lista_ruta[usu]

     if usu in range(len(lista_ruta)):
          print(f"este es la lista {lista_ruta[usu]}")
          nombre = input("nombre: ")
          os.rename(ruta_actual, ruta + nombre)
          actualizar_lista(ruta)

def lista_actual_vieja():

 print("esta es la vieja lista: ")
 print(lista_ruta)
 print("")
 print("")
 print("")
 print("esta es la nueva:")
 print(listar_seccion())



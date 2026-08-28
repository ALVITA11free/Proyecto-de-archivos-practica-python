
import funciones as fun
import menus as men

while True:
        
        men.menu_principal()
        try:
         usu = int(input("escoge una opcion: "))
        except:
            fun.limpiar_pantalla()
            print("Escribe un numero!!!!")
            input("continuar")
            continue
            
        match usu:
            case 1:
               fun.limpiar_pantalla()
               fun.crear_seccion()
            case 2:
                fun.limpiar_pantalla()
                fun.listar_seccion()
            case 3:
                fun.limpiar_pantalla()
                fun.menu_seccion()
                
            case 4:
                fun.limpiar_pantalla()
                fun.eliminar_seccion()
            case 5:
                pass
            case 6:
                fun.limpiar_pantalla()
                fun.renombrar_seccion()
            case 7:
                break
            case 8:
                fun.limpiar_pantalla()
                fun.lista_actual_vieja()
                
            case _:
                print("opcion no correcta, vuelve a intentarlo")


## ENTREGA FINAL - final final! ##
## Luis Vera Oliveros ##

import mod_backend as be
import mod_frontend as fe

while True:
    be.inicializa_db()
    fe.limpiar_consola()
    options = fe.give_me_optinos() 
    #print(options)
    if options == 1:
        be.agregar_producto()
    elif options == 2:
        be.mostrar_productos()
        input("\nPresione Enter para volver al menú...")
    elif options == 3:
        be.buscar_producto()
        input("\nPresione Enter para volver al menú...")
    elif options == 4:
        be.eliminar_producto()
        input("\nPresione Enter para volver al menú...")
    elif options == 5: # modificar producto
        print('cinco')
        input("\nPresione Enter para volver al menú...")
    elif options == 6: # alerta por stock inferior a un mínimo
        print('seis')
        input("\nPresione Enter para volver al menú...")
    elif options == 0:
        print()
        print('Gracias muchacho!por usar el programa. Hasta pronto!')
        print()
        break


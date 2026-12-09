#Programa administrador de Finanzas Personales

import json
import os
import time

#funcion para generar el sueldo----------------------------------------------------------
def salario():
    sueldo = float()

    while True:
            try:
                sueldo = float(input("Introduce tu sueldo: $"))
                if sueldo < 1:
                        raise ValueError
                
            
            except ValueError:
                print("Error: Debes ingresar un número entero o decimal, y mayor a 1")

                continue
                 
            while True:
                    print(f"\n¿Ganas ${sueldo:.2f}? (S/N): ")
                    seguro = input(str())
                    
                    if seguro.lower() == "s" or seguro.lower() == "si":
                        break
                    
                    if not "n" in seguro.lower():
                        print("\nNo comprendo lo que dices\n")
                        continue
                    else:
                        print("\nVa de nuevo\n")
                        break
                    
            if seguro.lower() == "n" or seguro.lower() == "no":
                continue
            
            break
    return sueldo
            
#Funcion para mostrar gastos en una tabla
#Esta funcion toma el diccionario de gastos como argumento para hacer la tabla-------------
def tabla_gastos(x):
    conceptlong = 0
    for palabra in x:
        if conceptlong < len(palabra):
            conceptlong = len(palabra)
            
    conceptvalue = 0
    for valor in x.values():
        if conceptvalue < len(str(valor)):
            conceptvalue = len(str(valor))

    print("\nEstos son tus gastos:\n")
    print("|-" + "-" * conceptlong + "-|" + "|-" + "-" * conceptvalue + "--|")
    for palabra, valor in x.items():
        #espacio = len(str(palabra))
        #espacio2 = len(str(valor))
        #print("", palabra, " " * abs(int(conceptlong) - int(espacio)), "=>", "$", valor)
        #print(f" {palabra} {" " * abs(int(conceptlong) - int(espacio))} => ${valor:.2f}")
        print(f" {palabra:<{conceptlong}}  => ${valor:.2f}")

    print("|---" + "-" * conceptlong + "-" * conceptvalue + "----|\n")





#Funcion generadora de diccionario--------------------------------------------------------

def diccionario_gastos(x):
    print("\nVamos a comenzar, me dices tus gastos\n")
    print("Teclea \"fin\" para salir\n")
    clave = ""
    diccionario = {}
    acumulado = 1
    while clave.lower() != "fin":

        if sum(diccionario.values()) >= x:
            print("No puedes ingresar mas conceptos, ya cubriste el saldo, prueba editar o borrar algunos")
            break
        
        while True:
            try:
                clave = input("Introduce concepto: ")
                if not clave.strip():
                    raise ValueError("El concepto no puede estar vacío")
                break
            except ValueError as e:
                print(f"Error: {e}")
                
        if clave.lower() in diccionario:
            print(f"El concepto '{clave}' ya está en tus gastos, pon otro nombre")
            continue
                        
        if clave.lower() == "fin":
            break
        
        while True:
            try:
                monto = float(input("Introduce monto: "))
                if monto <= 0:
                    raise ValueError

                acumulado = sum(diccionario.values()) + monto

                if acumulado > x:
                    print(f"Error: Este gasto supera tu sueldo. Te queda disponibles ${x - sum(diccionario.values()):.2f}")
                    continue
                
                break
            
            except ValueError:
                print("Error: Debes ingresar un número entero o decimal y mayor a 1")

        diccionario[clave.lower()] = monto
       
    return diccionario

    
#Funcion para el ahorro------------------------------------------------------------------------

def ahorro(x):

    ahorro_20 = sueldo *.2
    print(f"\nDeberías ahorrar de forma obligada la cantidad de ${ahorro_20:.2f}")
    if ahorro_20 > x:
        print(f"\nLamentablemente no puedes ahorrar el 20%")
        print("\nDeberías: Conseguir mas ingresos o reducir tus gustos")
    else:
        print("\nY si puedes ahorrar esa cantidad, ¡felicidades!")

    ahorrare = float(input(f"\nPara el apartado del ahorro, dame una cantidad igual o menor a ${x:.2f}, que es lo que te sobra: $"))
    while ahorrare > x or ahorrare < 1:
        ahorrare = float(input(f"\nLa cantidad debe ser igual o menor a ${x:.2f} y no debe ser menor que $1: $"))

    else:
            print(f"\nVamos a ahorrar la módica cantidad de ${ahorrare:.2f}\n")

    return ahorrare     

#Funcion para editar o eliminar gastos--------------------------------------------------------
def editar(dic, bandera=False):
#bandera True es para el segundo diccionario que es el de gustos
    print("Tus gastos son correctos o quieres eliminar/editar algun concepto?\n")
    suma_gastos = sum(dic.values())
    #linea siguiente a eliminar 
    print(f"Recuerda que la suma de tus gastos es de ${suma_gastos:.2f}")
    while True:
            print("1. Continuar \n2. Editar monto de concepto \n3. Agregar \n4. Eliminar\n")
            try:
                opciones1 = int(input("Introduce opción: "))
                if opciones1 not in [1, 2, 3, 4]:
                    raise ValueError
                
            
            except ValueError:
                print("\nIntroduce un número de opción válido: ")
                continue
            
            #continuar
            if opciones1 == 1:
                print("\nGenial, vamos allá!\n")
                break
            
            #editar
            elif opciones1 == 2:
                while True:
                    print("\nIntroduce 'cancelar' para salir de esta opción")
                    try:
                        concepto = input("\nIntroduce el nombre de un concepto de la lista: ")
                        if not concepto.strip():
                            raise ValueError("El concepto no puede estar vacío")

                        if concepto.strip().lower() == "cancelar":
                            print("\nOperación cancelada.\n")
                            concepto = None
                            break
                        
                        if concepto not in dic:
                            raise ValueError("Este concepto no existe en la lista")

                        break

                    except ValueError as e:
                        print(f"Error: {e}")

                if concepto is None:
                    continue

                while True:
                    try:
                        monto = input("Introduce monto: ")
                        if monto.strip().lower() == "cancelar":
                            break

                        monto = float(monto)
                        #if monto <= 0:
                        #    raise ValueError

                        if bandera == False:
                            print("entrando en bandera false")
                            print((sueldo - sum(dic.values()) + dic[concepto]))
                            if monto < (sueldo - sum(dic.values()) + dic[concepto]):
                                dic[concepto] = monto
                                print(f"Concepto {concepto}, con monto ${monto:.2f} agregado")
                                break
                            elif monto <= 0:
                                raise ValueError
                            else:
                                print("No puedes poner mas cantidad que tu sueldo")
                                continue
                        elif bandera == True:
                            if monto < (sueldo - la_suma_del_dic_de_basicos - este_dic + dic[concepto]):
                                continue
                            
                        break
                    except ValueError:
                        print("Error: Debes ingresar un número entero o decimal y mayor a 1")
                
                dic[concepto] = monto
                print("Concepto agregado")

                    
                    #hacer calculo de sueldo-gastos-valor_del_concepto o sueldo-gastos-gustos-valor_del_concepto
                    #verificar si no excede el gasto
                    #agregar a diccionario
                        

            #agregar
            elif opciones1 == 3:
                while True:
                    try:
                        concepto = str(input("Introduce un nuevo concepto: "))
                        if not concepto.strip():
                            raise ValueError("El concepto no puede estar vacío")
                        break
                    except ValueError as e:
                        print(f"Error: {e}")

                
                while True:
                    try:
                        monto = input("Introduce monto: ")
                        if monto.strip().lower() == "cancelar":
                            break

                        monto = float(monto)
                        if monto <= 0:
                            raise ValueError

                        if bandera == False:
                            if monto < (sueldo - sum(dic.values()) + dic[concepto]):
                                dic[concepto] = monto
                                print(f"Concepto {concepto}, con monto ${monto:.2f} agregado")
                                break
                            else:
                                raise ValueError
                            
                        if bandera == True:
                            if monto < (sueldo - la_suma_del_dic_de_basicos - este_dic + dic[concepto]):
                                continue
                            
                        break
                    except ValueError:
                        print("Error: Debes ingresar un número entero o decimal y mayor a 1")
                
                dic[concepto] = monto
                print("Concepto agregado")


            
            #eliminar    
            elif opciones1 == 4:
                concepto = input("Dame el nombre del concepto a eliminar: ")
                if concepto in dic:
                    del dic[concepto]
                    print(f"\nEl concepto '{concepto}' ha sido eliminado\n")
                else:
                    print("\nEse concepto no existe en tus gastos\n")


            suma_gastos = sum(dic.values())
            
                    
            tabla_gastos(dic)
            continue


#Funcion para sacar el porcentaje------------------------------------------------------
def porcentaje(x):
    porciento = int(x * 100 / sueldo)
    
    return porciento
                           
            
#---------------------------------------------------------------------------------------------------------------#

#Codigo
print("\nBienvenido a tu Gestor de Finanzas Personales...\n")

#Cargar perfil-----------------------------------------------------------------#
while True:
    cargar = input("¿Ya cuentas con un perfil financiero en este programa? (S/N): ").strip().lower()

    if cargar == "s" or cargar == "si":
        nombre_usuario = input("Introduce tu nombre de usuario: ").strip().lower()
        nombre_archivo = f"{nombre_usuario}.json"
        
        if os.path.exists(nombre_archivo):
            print("Cargando...")
            with open(nombre_archivo, "r") as archivo:
                perfil_financiero = json.load(archivo)
                sueldo = perfil_financiero.get("sueldo")
                dc_gastos = perfil_financiero.get("necesidades")
                dc_estilo = perfil_financiero.get("estilo")
                bandera = True
                print("Proceso completado\n")
                print(f"Tu sueldo es: ${sueldo:.2f}")
                break
                
        else:
            print(f"\nNo encontré ningún archivo con el nombre '{nombre_usuario}'. Intenta nuevamente.\n")
            continue

    elif cargar == "n" or cargar == "no":
        print("\nVamos a comenzar\n")
        bandera = False
        break
    else:
        print("No comprendo esa entrada")
        continue
    

#Invoca funcion de salario------------------------------------------------------------------#
if bandera == False:
    sueldo = salario()



           
#Invoca funciones, genera diccionario---------
nb = "NECESIDADES BASICAS"
if bandera == False:
    print(f"\n{nb}")
    dc_gastos = diccionario_gastos(sueldo)

#Muestra en forma de tabla
tabla_gastos(dc_gastos)

#Edita diccionario
#editar(dc_gastos)

#Muestra suma de valores de diccionario antes de editar
suma_gastos = sum(dc_gastos.values())
print(f"Tus gastos de {nb} son de ${suma_gastos:.2f}")

#Prueba de editar dic
editar(dc_gastos)

#Muestra la suma despues de editar
suma_basicas = sum(dc_gastos.values())
print(f"Tus gastos de {nb} son de ${suma_basicas:.2f}")


#Guarda en una variable el resultado de la resta de sueldo - necesidades
sobra = (sueldo-sum(dc_gastos.values()))



#Invoca funciones, genera diccionario---------
ev = "GUSTOS / ESTILO DE VIDA"
if bandera == False:
    print(f"\n{ev}")
    dc_estilo = diccionario_gastos(sobra)

#Muestra en forma de tabla
tabla_gastos(dc_estilo)

#Edita diccionario
#editar(dc_estilo)

#Muestra suma de valores de diccionario
suma_estilo = sum(dc_estilo.values())
print(f"Tus gastos de {ev} son de ${suma_estilo:.2f}")

#Edita diccionario
editar(dc_estilo, True)

#Muestra la suma despues de editar
suma_estilo = sum(dc_estilo.values())
print(f"Tus gastos de {ev} son de ${suma_estilo:.2f}")


#Cuanto queda libre
remanente = sueldo - suma_gastos - suma_estilo
ahorro_v = ahorro(remanente)

#Imprime porcentajes
print("Así se ven tus finanzas:\n")

gastos_porcentaje = porcentaje(suma_gastos)
print(f"Tus Necesidades Básicas: {gastos_porcentaje}%")

estilo_porcentaje = porcentaje(suma_estilo)
print(f"Tus Gustos / Estilo de vida: {estilo_porcentaje}%")

ahorro_porcentaje = porcentaje(ahorro_v)
print(f"Tu ahorro: {ahorro_porcentaje}%")

#Importar json y nombrar al perfil----------------------------

while True:
    guardar = input("\n¿Quieres guardar los datos ingresados? (S/N): ").strip().lower()
    if guardar == "s" or guardar == "si":
        nombre_usuario = input("Dame un nombre para guardar tu perfil: ").strip().lower()
        nombre_archivo = f"{nombre_usuario}.json"
        perfil_financiero = {"sueldo": sueldo, "necesidades": dc_gastos, "estilo": dc_estilo}
        
        with open(nombre_archivo, "w") as archivo:
            json.dump(perfil_financiero, archivo, indent=4)
        print(f"\n¡Listo! Tus datos se han guardado en {nombre_archivo}")
        break
        
    elif guardar == "n" or guardar == "no":
        print("\nAquí no pasó nada")
        break
    else:
        print("\nNo comprendo lo que quieres decir :s")
        continue

print("\nFin del programa. Por favor cierre esta ventana.")

#codigo que puedo hacer

#codigo complejo
#como hacer para que se muestre cuando sacas dinero para hacer un pago, como yo que lo tengo ahorrado y a veces acumulo mas dinero que loque ncesito
#darle opcion para que puedas agregar no sueldo pero algun ingreso extra que te llego fuera de tiempo esperado
#hacer que se pueda exportar a excel o a una imagen donde se vean tus gastos
 











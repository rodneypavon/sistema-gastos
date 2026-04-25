import json
from datetime import datetime
total_egresos = 0
total_ingresos = 0
datos = {"movimiento":[],"historial de acciones":[],"nombres":[]}
try:
    with open("prueba.json", "r") as archivo:
        datos = json.load(archivo)
except FileNotFoundError:
    print("el archivo no existe")
    while True:
        desicion_ = input("desea crear un nuevo json? s/n\n").lower()
        if desicion_ not in("s","n"):
            print("solo S o N por favor")
            continue
        elif desicion_ == "s":
            print("AGREGA 4 TIPOS DE INGRESOS EJ:SUELDO,AGUINALDO,REGALOS,ETC (ESTOS SE USARAN SIEMPRE)")
            ingreso1 = input("nombre de ingreso1: ")
            ingreso2 = input("nombre de ingreso2: ")
            ingreso3 = input("nombre de ingreso3: ")
            ingreso4 = input("nombre de ingreso4: ")
            ingresos = {"ingreso1": ingreso1,"ingreso2": ingreso2,"ingreso3": ingreso3,"ingreso4": ingreso4}
            print("AHORA AGREGA 10 TIPO DE EGRESO/GASTOS (SE USARAN SIEMPRE)")
            egreso1 = input("nombre de egreso1: ")
            egreso2 = input("nombre de egreso2: ")
            egreso3 = input("nombre de egreso3: ")
            egreso4 = input("nombre de egreso4: ")
            egreso5 = input("nombre de egreso5: ")
            egreso6 = input("nombre de egreso6: ")
            egreso7 = input("nombre de egreso7: ")
            egreso8 = input("nombre de egreso8: ")
            egreso9 = input("nombre de egreso9: ")
            egreso10 = input("nombre de egreso10: ")
            egresos = {"egreso1": egreso1,"egreso2": egreso2,"egreso3": egreso3,"egreso4": egreso4,"egreso5": egreso5,"egreso6": egreso6,"egreso7": egreso7,"egreso8": egreso8,"egreso9": egreso9,"egreso10": egreso10}
            nombres = {"ingresos":ingresos,"egresos":egresos}
            datos["nombres"].append(nombres)
            with open("prueba.json", "w") as archivo:
                json.dump(datos, archivo)
                print("se a creado el archivo")
                break
except json.JSONDecodeError:
    print("el archivo esta corrupto")
    while True:
        desicion_ = input("desea crear un nuevo json? s/n\n").lower()
        if desicion_ not in("s","n"):
            print("solo S o N por favor")
            continue
        elif desicion_ == "s":
            with open("prueba.json", "w") as archivo:
                json.dump(datos, archivo)
                print("se a creado el archivo")
                break
        else:
            print("importa tu json original a este dispositivo")
            exit()
primera_vez = True
while True:    
    if primera_vez:
        print("HOLA QUE ACCION DESEA REALIZAR?")
        primera_vez = False
    if not primera_vez:
        print("QUE ACCION DESEA VOLVER A REALIZAR? (LOS CAMBIOS SOLO SE GUARDAN AL SALIR CON EL 7)")
        print("1. Agregar ingreso")
        print("2. Agregar egreso")
        print("3. Ver Balance")
        print("4. Ver gasto por categoria")
        print("5. Ver ultimos 5 movimientos")
        print("6. Editar nombres")
        print("7. Salir")
        eleccion_1 = input("eleccion: ")
        if eleccion_1 not in("1","2","3","4","5","6","7"):
            print("SOLO NUMEROS DE 1 AL 8")
            continue
        elif eleccion_1  == "1":
            while True:
                nombres_ing = datos["nombres"][0]["ingresos"]
                print("Que tipo de ingreso es?")
                print("1. ",nombres_ing["ingreso1"])
                print("2. ",nombres_ing["ingreso2"])
                print("3. ",nombres_ing["ingreso3"])
                print("4. ",nombres_ing["ingreso4"])
                eleccion2 = input("numero de nombre de ingreso: ")
                if eleccion2 not in("1","2","3","4"):
                    print("solo numeros del 1 al 4")
                    continue
                else:
                    if eleccion2 == "1":
                        eleccion2 = nombres_ing["ingreso1"]
                    elif eleccion2 == "2":
                        eleccion2 = nombres_ing["ingreso2"]
                    elif eleccion2 == "3":
                        eleccion2 = nombres_ing["ingreso3"]
                    elif eleccion2 == "4":
                        eleccion2 = nombres_ing["ingreso4"]
                    cant_in = input("cantidad ingreso: ")
                    descripcion = input("descripcion: ")
                    dingresos = {"nombre":eleccion2,"ingreso": cant_in,"descripcion":descripcion}
                    datos["movimiento"].append(dingresos)
                    registro_ingresos = {"tipo":eleccion2,"nombre":eleccion2,"valor":cant_in,"descripcion":descripcion,"fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
                    datos["historial de acciones"].append(registro_ingresos)
                    with open("prueba.json", "w") as archivo:
                        json.dump(datos,archivo)
                        print("se guardo correctamente")
                    break
        elif eleccion_1 == "2":
            while True:
                nombres_ing = datos["nombres"][0]["egresos"]
                print("1. ",nombres_ing["egreso1"])
                print("2. ",nombres_ing["egreso2"])
                print("3. ",nombres_ing["egreso3"])
                print("4. ",nombres_ing["egreso4"])
                print("5. ",nombres_ing["egreso5"])
                print("6. ",nombres_ing["egreso6"])
                print("7. ",nombres_ing["egreso7"])
                print("8. ",nombres_ing["egreso8"])
                print("9. ",nombres_ing["egreso9"])
                print("10. ",nombres_ing["egreso10"])
                eleccion3 = input("igrese egreso numero: ")
                if eleccion3 not in("1","2","3","4","5","6","7","8","9","10"):
                    print("solo numeros del 1 al 10")
                    continue
                elif eleccion3 == "1":
                    eleccion3 = nombres_ing["egreso1"]
                elif eleccion3 == "2":
                    eleccion3 = nombres_ing["egreso2"]
                elif eleccion3 == "3":
                    eleccion3 = nombres_ing["egreso3"]
                elif eleccion3 == "4":
                    eleccion3 = nombres_ing["egreso4"]
                elif eleccion3 == "5":
                    eleccion3 = nombres_ing["egreso5"]
                elif eleccion3 == "6":
                    eleccion3 = nombres_ing["egreso6"]
                elif eleccion3 == "7":
                    eleccion3 = nombres_ing["egreso7"]
                elif eleccion3 == "8":
                    eleccion3 = nombres_ing["egreso8"]
                elif eleccion3 == "9":
                    eleccion3 = nombres_ing["egreso9"]
                elif eleccion3 == "10":
                    eleccion3 = nombres_ing["egreso10"]
                gasto = input("de cuanto fue el gasto?: ")
                descripcion = input("descripcion: ")
                degresos ={"nombre":eleccion3,"gasto":gasto,"descripcion":descripcion,"fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
                datos["movimiento"].append(degresos)
                registro_egresos = {"tipo":eleccion3,"nombre":eleccion3,"gasto":gasto,"descripcion":descripcion,"fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
                datos["historial de acciones"].append(registro_egresos)
                with open("prueba.json", "w") as archivo:
                        json.dump(datos,archivo)
                        print("se guardo correctamente")
                break
        elif eleccion_1  == "3":
            total_egresos = 0
            total_ingresos = 0
            for mov in datos["movimiento"]:
                if "ingreso" in mov:
                    total_ingresos = total_ingresos + int(mov["ingreso"])
                if "gasto" in mov:
                    total_egresos = total_egresos + int(mov["gasto"])
            balance =  total_ingresos - total_egresos
            print("tu balance es de ",balance," guaranies")
        elif eleccion_1 == "4":
            encontrado = False
            while True:
                nombres_ing = datos["nombres"][0]["egresos"]
                print("que categoria quieres buscar")
                print("1. ",nombres_ing["egreso1"])
                print("2. ",nombres_ing["egreso2"])
                print("3. ",nombres_ing["egreso3"])
                print("4. ",nombres_ing["egreso4"])
                print("5. ",nombres_ing["egreso5"])
                print("6. ",nombres_ing["egreso6"])
                print("7. ",nombres_ing["egreso7"])
                print("8. ",nombres_ing["egreso8"])
                print("9. ",nombres_ing["egreso9"])
                print("10. ",nombres_ing["egreso10"])
                eleccion4 = input("que numero de categoria quieres?: ")
                if eleccion4 not in("1","2","3","4","5","6","7","8","9","10"):
                    print("solo numeros del 1 al 10")
                    continue
                elif eleccion4 == "1":
                    eleccion4 = nombres_ing["egreso1"]
                elif eleccion4 == "2":
                    eleccion4 = nombres_ing["egreso2"]
                elif eleccion4 == "3":
                    eleccion4 = nombres_ing["egreso3"]
                elif eleccion4 == "4":
                    eleccion4 = nombres_ing["egreso4"]
                elif eleccion4 == "5":
                    eleccion4 = nombres_ing["egreso5"]
                elif eleccion4 == "6":
                    eleccion4 = nombres_ing["egreso6"]
                elif eleccion4 == "7":
                    eleccion4 = nombres_ing["egreso7"]
                elif eleccion4 == "8":
                    eleccion4 = nombres_ing["egreso8"]
                elif eleccion4 == "9":
                    eleccion4 = nombres_ing["egreso9"]
                elif eleccion4 == "10":
                    eleccion4 = nombres_ing["egreso10"]
                for busc in datos["movimiento"]:
                    if busc["nombre"] == eleccion4:
                        print("Fecha: ",busc["fecha"])
                        print("Nombre: ",busc["nombre"])
                        print("Gasto: ",busc["gasto"])
                        print("descripcion: ",busc["descripcion"])
                        encontrado = True
                if not encontrado:
                    print("no tienes todavia gastos")
                    break
        elif eleccion_1 == "5":
            mov = datos["historial de acciones"][-5:]
            for busc in mov:
                print("Fecha: ",busc["fecha"])
                print("Nombre: ",busc["nombre"])
                print("Gasto: ",busc["gasto"])
                print("descripcion: ",busc["descripcion"])
        elif eleccion_1 == "6":
            nombres_ing = datos["nombres"][0]["egresos"]
            nombres_eng = datos["nombres"][0]["ingresos"]
            print("1. ",nombres_ing["egreso1"])
            print("2. ",nombres_ing["egreso2"])
            print("3. ",nombres_ing["egreso3"])
            print("4. ",nombres_ing["egreso4"])
            print("5. ",nombres_ing["egreso5"])
            print("6. ",nombres_ing["egreso6"])
            print("7. ",nombres_ing["egreso7"])
            print("8. ",nombres_ing["egreso8"])
            print("9. ",nombres_ing["egreso9"])
            print("10. ",nombres_ing["egreso10"])
            print("11. ",nombres_eng["ingreso1"])
            print("12. ",nombres_eng["ingreso2"])
            print("13. ",nombres_eng["ingreso3"])
            print("14. ",nombres_eng["ingreso4"])            
            eleccion5 = input("que numero queres borrar: ")
            if eleccion5 not in("1","2","3","4","5","6","7","8","9","10","11","12","13","14"):
                print("solo numeros del 1 al 14")
            elif eleccion5 == "1":
                eleccion5 = nombres_ing["egreso1"]
                nuevo = input("nuevo nombre: ")
                nombres_ing["egreso1"] = nuevo
            elif eleccion5 == "2":
                eleccion5 = nombres_ing["egreso2"]
                nuevo = input("nuevo nombre: ")
                nombres_ing["egreso2"] = nuevo
            elif eleccion5 == "3":
                eleccion5 = nombres_ing["egreso3"]
                nuevo = input("nuevo nombre: ")
                nombres_ing["egreso3"] = nuevo
            elif eleccion5 == "4":
                eleccion5 = nombres_ing["egreso4"]
                nuevo = input("nuevo nombre: ")
                nombres_ing["egreso4"] = nuevo
            elif eleccion5 == "5":
                eleccion5 = nombres_ing["egreso5"]
                nuevo = input("nuevo nombre: ")
                nombres_ing["egreso5"] = nuevo
            elif eleccion5 == "6":
                eleccion5 = nombres_ing["egreso6"]
                nuevo = input("nuevo nombre: ")
                nombres_ing["egreso6"] = nuevo
            elif eleccion5 == "7":
                eleccion5 = nombres_ing["egreso7"]
                nuevo = input("nuevo nombre: ")
                nombres_ing["egreso7"] = nuevo
            elif eleccion5 == "8":
                eleccion5 = nombres_ing["egreso8"]
                nuevo = input("nuevo nombre: ")
                nombres_ing["egreso8"] = nuevo
            elif eleccion5 == "9":
                eleccion5 = nombres_ing["egreso9"]
                nuevo = input("nuevo nombre: ")
                nombres_ing["egreso9"] = nuevo
            elif eleccion5 == "10":
                eleccion5 = nombres_eng["egreso10 "]
                nuevo = input("nuevo nombre: ")
                nombres_ing["egreso10"] = nuevo
            elif eleccion5 == "1":
                eleccion5 = nombres_eng["ingreso1"]
                nuevo = input("nuevo nombre: ")
                nombres_eng["ingreso11"] = nuevo
            elif eleccion5 == "2":
                eleccion5 = nombres_eng["ingreso2"]
                nuevo = input("nuevo nombre: ")
                nombres_eng["ingreso12"] = nuevo
            elif eleccion5 == "3":
                eleccion5 = nombres_eng["ingreso3"]
                nuevo = input("nuevo nombre: ")
                nombres_eng["ingreso3"] = nuevo
            elif eleccion5 == "14":
                eleccion5 = nombres_eng["ingreso4"]
                nuevo = input("nuevo nombre: ")
                nombres_ieng["ingreso4"] = nuevo
        elif eleccion_1 == "7":
            while True:
                desicion = input("estas seguro? s/n\n")
                if desicion not in("s","n"):
                    print("solo n o s")
                    continue
                elif desicion == "s":
                    with open("prueba.json", "w") as archivo:
                        json.dump(datos,archivo)
                    exit()
                else:
                    break
                continue
                
               
            


import config as cf
import sys
import controller
from DISClib.ADT import list as lt
from DISClib.DataStructures import mapentry as me
from DISClib.ADT import orderedmap as om
import datetime
assert cf



# Print de la carga de datos
def printDatosCargados(ctlg, sample=5):

    sizeAr = lt.size(ctlg['players'])
    print("Los", sample, "primeros jugadores ordenados son:")
    print()
    i = 1
    while i <= sample:
        player = lt.getElement(ctlg['players'], i)
        print('Nombre: ' + player['long_name'])
        print('Edad: ' + player['age'])
        print('Altura: ' + player['height_cm'])
        print('Peso: ' + player['weight_kg'])
        print('Nacionalidad: ' + player['nationality_name'])
        print()
        i += 1
    print("Los", sample, "ultimos jugadoress ordenados son:")
    print()
    i = sizeAr - sample
    while i < sizeAr:
        player = lt.getElement(ctlg['players'], i)
        print('Nombre: ' + player['long_name'])
        print('Edad: ' + player['age'])
        print('Altura: ' + player['height_cm'])
        print('Peso: ' + player['weight_kg'])
        print('Nacionalidad: ' + player['nationality_name'])
        print()
        i += 1


# Print del Requerimiento 1
def printReq1(jugadores, sample=5):
    sizelist = lt.size(jugadores)
    x = lt.getElement(jugadores, 1)
    print("Nombre de la liga: " + x['league_name'])
    print("Nivel de la liga: " + x['league_level'])
    print()
    if ( sizelist < sample):
        print("Los últimos", sizelist, " jugadores agregados al club son...")
        print()
        for player in lt.iterator(jugadores):
            print('Nombre: ' + player['long_name'])
            print('Edad: ' + player['age'])
            print('Nacimiento: ' + player['dob'])
            print('Nacionalidad: ' + player['nationality_name'])
            print('Contrato: ' + player['value_eur'])
            print('Salario: ' + player['wage_eur'])
            print('Cláusula: ' + player['release_clause_eur'])
            print('Vinculación: ' + player['club_joined'])
            print('Posiciones: ' + player['player_positions'])
            if ( player['player_traits'] == "" ):
                print('Comentarios: Desconocido')
            else:
                print('Comentarios: ' + player['player_traits'])
            if ( player['player_tags'] == "" ):
                print('Tags: Desconocido')
            else:
                print('Tags: ' + player['player_tags'])
            print()
    else:
        i = 1
        while i <= sample:
            player = lt.getElement(jugadores, i)
            print('Nombre: ' + player['long_name'])
            print('Edad: ' + player['age'])
            print('Nacimiento: ' + player['dob'])
            print('Nacionalidad: ' + player['nationality_name'])
            print('Contrato: ' + player['value_eur'])
            print('Salario: ' + player['wage_eur'])
            print('Cláusula: ' + player['release_clause_eur'])
            print('Vinculación: ' + player['club_joined'])
            print('Posiciones: ' + player['player_positions'])
            if ( player['player_traits'] == "" ):
                print('Comentarios: Desconocido')
            else:
                print('Comentarios: ' + player['player_traits'])
            if ( player['player_tags'] == "" ):
                print('Tags: Desconocido')
            else:
                print('Tags: ' + player['player_tags'])
            print()
            print()
            i += 1


# Print del Requerimiento 2
def printReq2(jugadores, sample=3):
    sizelist = lt.size(jugadores)
    print("Existen", sizelist, " jugadores que cumplen con los requisitos")
    print()

    if ( sizelist < sample):
        print("Estos son...")
        print()
        for player in lt.iterator(jugadores):
            print('Nombre: ' + player['short_name'])
            print('Edad: ' + player['age'])
            print('Nacimiento: ' + player['dob'])
            print('Nacionalidad: ' + player['nationality_name'])
            print('Contrato: ' + player['value_eur'])
            print('Salario: ' + player['wage_eur'])
            print('Cláusula: ' + player['release_clause_eur'])
            print('Potencial: ' + player['potential'])
            print('Desempeño: ' + player['overall'])
            print('Vinculación: ' + player['club_joined'])
            print('Posiciones: ' + player['player_positions'])
            if ( player['player_traits'] == "" ):
                print('Comentarios: Desconocido')
            else:
                print('Comentarios: ' + player['player_traits'])
            if ( player['player_tags'] == "" ):
                print('Tags: Desconocido')
            else:
                print('Tags: ' + player['player_tags'])
            print()
    else:
        print("Los", sample, "primeros jugadores ordenados son:")
        print()
        i = 1
        while i <= sample:
            player = lt.getElement(jugadores, i)
            print('Nombre: ' + player['short_name'])
            print('Edad: ' + player['age'])
            print('Nacimiento: ' + player['dob'])
            print('Nacionalidad: ' + player['nationality_name'])
            print('Contrato: ' + player['value_eur'])
            print('Salario: ' + player['wage_eur'])
            print('Cláusula: ' + player['release_clause_eur'])
            print('Potencial: ' + player['potential'])
            print('Desempeño: ' + player['overall'])
            print('Posiciones: ' + player['player_positions'])
            if ( player['player_traits'] == "" ):
                print('Comentarios: Desconocido')
            else:
                print('Comentarios: ' + player['player_traits'])
            if ( player['player_tags'] == "" ):
                print('Tags: Desconocido')
            else:
                print('Tags: ' + player['player_tags'])
            print()
            i += 1
        print("Los", sample, "ultimos jugadoress ordenados son:")
        print()
        i = sizelist - sample
        while i < sizelist:
            player = lt.getElement(jugadores, i)
            print('Nombre: ' + player['short_name'])
            print('Edad: ' + player['age'])
            print('Nacimiento: ' + player['dob'])
            print('Nacionalidad: ' + player['nationality_name'])
            print('Contrato: ' + player['value_eur'])
            print('Salario: ' + player['wage_eur'])
            print('Cláusula: ' + player['release_clause_eur'])
            print('Potencial: ' + player['potential'])
            print('Desempeño: ' + player['overall'])
            print('Posiciones: ' + player['player_positions'])
            if ( player['player_traits'] == "" ):
                print('Comentarios: Desconocido')
            else:
                print('Comentarios: ' + player['player_traits'])
            if ( player['player_tags'] == "" ):
                print('Tags: Desconocido')
            else:
                print('Tags: ' + player['player_tags'])
            print()
            i += 1

# Print del Requerimiento 3
def printReq3(jugadores, sample=3):
    sizelist = lt.size(jugadores)
    print("Existen", sizelist, " jugadores que cumplen con los requisitos")
    print()

    if ( sizelist < sample):
        print("Estos son...")
        print()
        for player in lt.iterator(jugadores):
            print('Nombre: ' + player['long_name'])
            print('Edad: ' + player['age'])
            print('Nacimiento: ' + player['dob'])
            print('Nacionalidad: ' + player['nationality_name'])
            print('Contrato: ' + player['value_eur'])
            print('Salario: ' + player['wage_eur'])
            print('Club: ' + player['club_name'])
            print('Liga: ' + player['league_name'])
            print('Potencial: ' + player['potential'])
            print('Desempeño: ' + player['overall'])
            print('Posiciones: ' + player['player_positions'])
            if ( player['player_traits'] == "" ):
                print('Comentarios: Desconocido')
            else:
                print('Comentarios: ' + player['player_traits'])
            if ( player['player_tags'] == "" ):
                print('Tags: Desconocido')
            else:
                print('Tags: ' + player['player_tags'])
            print()
    else:
        print("Los", sample, "primeros jugadores ordenados son:")
        print()
        i = 1
        while i <= sample:
            player = lt.getElement(jugadores, i)
            print('Nombre: ' + player['short_name'])
            print('Edad: ' + player['age'])
            print('Nacimiento: ' + player['dob'])
            print('Nacionalidad: ' + player['nationality_name'])
            print('Contrato: ' + player['value_eur'])
            print('Salario: ' + player['wage_eur'])
            print('Club: ' + player['club_name'])
            print('Liga: ' + player['league_name'])
            print('Potencial: ' + player['potential'])
            print('Desempeño: ' + player['overall'])
            print('Vinculación: ' + player['club_joined'])
            print('Posiciones: ' + player['player_positions'])
            if ( player['player_traits'] == "" ):
                print('Comentarios: Desconocido')
            else:
                print('Comentarios: ' + player['player_traits'])
            if ( player['player_tags'] == "" ):
                print('Tags: Desconocido')
            else:
                print('Tags: ' + player['player_tags'])
            print()
            i += 1
        print("Los", sample, "ultimos jugadoress ordenados son:")
        print()
        i = sizelist - sample
        while i < sizelist:
            player = lt.getElement(jugadores, i)
            print('Nombre: ' + player['short_name'])
            print('Edad: ' + player['age'])
            print('Nacimiento: ' + player['dob'])
            print('Nacionalidad: ' + player['nationality_name'])
            print('Contrato: ' + player['value_eur'])
            print('Salario: ' + player['wage_eur'])
            print('Club: ' + player['club_name'])
            print('Liga: ' + player['league_name'])
            print('Potencial: ' + player['potential'])
            print('Desempeño: ' + player['overall'])
            print('Vinculación: ' + player['club_joined'])
            print('Posiciones: ' + player['player_positions'])
            if ( player['player_traits'] == "" ):
                print('Comentarios: Desconocido')
            else:
                print('Comentarios: ' + player['player_traits'])
            if ( player['player_tags'] == "" ):
                print('Tags: Desconocido')
            else:
                print('Tags: ' + player['player_tags'])
            print()
            i += 1

# Print del Requerimiento 4
def printReq4(jugadores, sample=3):
    sizelist = lt.size(jugadores)
    print("Existen", sizelist, " jugadores que cumplen con los requisitos")
    print()

    if ( sizelist < sample):
        print("Estos son...")
        print()
        for player in lt.iterator(jugadores):
            print('Nombre: ' + player['short_name'])
            print('Edad: ' + player['age'])
            print('Nacimiento: ' + player['dob'])
            print('Nacionalidad: ' + player['nationality_name'])
            print('Contrato: ' + player['value_eur'])
            print('Salario: ' + player['wage_eur'])
            print('Club: ' + player['club_name'])
            print('Liga: ' + player['league_name'])
            print('Potencial: ' + player['potential'])
            print('Desempeño: ' + player['overall'])
            print('Posiciones: ' + player['player_positions'])
            if ( player['player_traits'] == "" ):
                print('Comentarios: Desconocido')
            else:
                print('Comentarios: ' + player['player_traits'])
            if ( player['player_tags'] == "" ):
                print('Tags: Desconocido')
            else:
                print('Tags: ' + player['player_tags'])
            print()
    else:
        print("Los", sample, "primeros jugadores ordenados son:")
        print()
        i = 1
        while i <= sample:
            player = lt.getElement(jugadores, i)
            print('Nombre: ' + player['short_name'])
            print('Edad: ' + player['age'])
            print('Nacimiento: ' + player['dob'])
            print('Nacionalidad: ' + player['nationality_name'])
            print('Contrato: ' + player['value_eur'])
            print('Salario: ' + player['wage_eur'])
            print('Club: ' + player['club_name'])
            print('Liga: ' + player['league_name'])
            print('Potencial: ' + player['potential'])
            print('Desempeño: ' + player['overall'])
            print('Posiciones: ' + player['player_positions'])
            if ( player['player_traits'] == "" ):
                print('Comentarios: Desconocido')
            else:
                print('Comentarios: ' + player['player_traits'])
            if ( player['player_tags'] == "" ):
                print('Tags: Desconocido')
            else:
                print('Tags: ' + player['player_tags'])
            print()
            i += 1
        print("Los", sample, "ultimos jugadoress ordenados son:")
        print()
        i = sizelist - sample
        while i < sizelist:
            player = lt.getElement(jugadores, i)
            print('Nombre: ' + player['short_name'])
            print('Edad: ' + player['age'])
            print('Nacimiento: ' + player['dob'])
            print('Nacionalidad: ' + player['nationality_name'])
            print('Contrato: ' + player['value_eur'])
            print('Salario: ' + player['wage_eur'])
            print('Club: ' + player['club_name'])
            print('Liga: ' + player['league_name'])
            print('Potencial: ' + player['potential'])
            print('Desempeño: ' + player['overall'])
            print('Posiciones: ' + player['player_positions'])
            if ( player['player_traits'] == "" ):
                print('Comentarios: Desconocido')
            else:
                print('Comentarios: ' + player['player_traits'])
            if ( player['player_tags'] == "" ):
                print('Tags: Desconocido')
            else:
                print('Tags: ' + player['player_tags'])
            print()
            i += 1









cont = controller.init()
fifa_file = 'fifa-players-2022-utf8-large.csv'

def printMenu():
    print("Bienvenido")
    print("1- Cargar información en el catálogo.")
    print("2- Consultar de las cinco adquisiciones más recientes de un club.")
    print("3- Reportar jugadores por posición, desempeño, potencial y salario.")
    print("4- Reportar jugadores por etiqueta y salario.")
    print("5- Reportar jugadores por característica y nacimiento.")
    print("6- ")

catalog = None

"""
Menu principal
"""
while True:
    printMenu()
    inputs = input('Seleccione una opción para continuar\n')
    if int(inputs[0]) == 1:
        print("Cargando información de los archivos ....")
        controller.loadData(cont, fifa_file)
        print('Jugadoress cargados: ' + str(controller.playersSize(cont)))
        printDatosCargados(cont)
        print()
        print()

    elif int(inputs[0]) == 2:
        clubName = input("Nombre del club: ")
        retorna = controller.clubJugadoresRecientes(cont, clubName)
        printReq1(retorna)
    
    elif int(inputs[0]) == 3:
        posicion = input("Posición del jugador: ")
        liminfDesempeño = int(input("Límite inferior para el desempeño global del jugador: "))
        limsupDesempeño = int(input("Límite superior para el desempeño global del jugador: "))
        liminfPotencial = int(input("Límite inferior para el potencial global del jugador: "))
        limsupPotencial = int(input("Límite superior para el potencial global del jugador: "))
        liminfSalario = float(input("Límite inferior para el salario global del jugador: "))
        limsupSalario = float(input("Límite superior para el salario global del jugador: "))
        retorna = controller.jugadoresPosDesPotSal(cont,
                                                   posicion,
                                                   liminfDesempeño,
                                                   limsupDesempeño,
                                                   liminfPotencial,
                                                   limsupPotencial,
                                                   liminfSalario,
                                                   limsupSalario)
        printReq2(retorna)
    
    elif int(inputs[0]) ==4:
        tagName = input("Etiqueta del jugador: ")
        liminfSalario = input("Límite inferior para el salario del jugador: ")
        limsupSalario = input("Límite superior para el salario del jugador: ")
        retorna = controller.jugadoresTagWag(cont,
                                             tagName,
                                             liminfSalario,
                                             limsupSalario,)
        printReq3(retorna)
        
    elif int(inputs[0]) == 5:
        traitName = input("Característica del jugador: ")
        liminfNacimiento = input("Límite inferior para el nacimiento del jugador: ")
        limsupNacimiento = input("Límite superior para el nacimiento del jugador: ")
        liminfNacimiento = datetime.datetime.strptime(liminfNacimiento, '%Y-%m-%d')
        limsupNacimiento = datetime.datetime.strptime(limsupNacimiento, '%Y-%m-%d')
        retorna = controller.jugadoresCarNac(cont,
                                             traitName,
                                             liminfNacimiento,
                                             limsupNacimiento,)
        printReq4(retorna)
    

        
        

            
     
          


        

       
        


        
        

        

    else:
        sys.exit(0)
sys.exit(0)

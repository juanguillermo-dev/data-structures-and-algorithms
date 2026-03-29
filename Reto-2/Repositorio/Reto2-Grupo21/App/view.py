
import config as cf
import sys
import controller
from DISClib.ADT import list as lt
assert cf

default_limit = 1000
sys.setrecursionlimit(default_limit*10)



# Inicializacion de la comunicacion con el controlador

def newController():
    control = controller.newController()
    return control

def referentes(control, lista, busqueda, tipo, referencia):
    encontrado = controller.referentes(control, lista, busqueda, tipo, referencia)
    return encontrado


# ===================================
# Funciones para imprimir resultados
# ===================================



# Print de la carga de datos
def printDatosCargados(ctlg, sample=3):

    sizeAr = lt.size(ctlg['artists'])
    print("Los", sample, "primeros artistas ordenados son:")
    i = 1
    while i <= sample:
        album = lt.getElement(ctlg['artists'], i)
        print('Nombre: ' + album['name'])
        print('Géneros: ' + album['genres']) 
        print('Popularidad: ' + album['artist_popularity'])
        print('Seguidores: ' + album['followers'])
        print()
        i += 1
    print("Los", sample, "ultimos artistas ordenados son:")
    i = sizeAr - sample
    while i < sizeAr:
        album = lt.getElement(ctlg['artists'], i)
        print('Nombre: ' + album['name'])
        print('Géneros: ' + album['genres']) 
        print('Popularidad: ' + album['artist_popularity'])
        print('Seguidores: ' + album['followers'])
        print()
        i += 1

    sizeAl = lt.size(ctlg['albums'])
    print("Los", sample, "primeros albumes ordenados son:")
    i = 1
    while i <= sample:
        album = lt.getElement(ctlg['albums'], i)
        print('Nombre: ' + album['name'])
        print('Tipo: ' + album['album_type']) 
        print('Mercados: ' + album['available_markets'])
        print('Fecha: ' + album['release_date'])
        print()
        i += 1
    print("Los", sample, "ultimos albumes ordenados son:")
    i = sizeAl - sample
    while i < sizeAl:
        album = lt.getElement(ctlg['albums'], i)
        print('Nombre: ' + album['name'])
        print('Tipo: ' + album['album_type']) 
        print('Mercados: ' + album['available_markets'])
        print('Fecha: ' + album['release_date'])
        print()
        i += 1

    sizeTr = lt.size(ctlg['tracks'])
    print("Las", sample, "primeras canciones ordenadas son:")
    i = 1
    while i <= sample:
        track = lt.getElement(ctlg['tracks'], i)
        print('Nombre: ' + track['name'])
        print('Duración: ' + track['duration_ms']) 
        print('Número: ' + track['track_number'])
        print()
        i += 1
    print("Las", sample, "ultimas canciones ordenadas son:")
    i = sizeTr - sample
    while i < sizeTr:
        track = lt.getElement(ctlg['tracks'], i)
        print('Nombre: ' + track['name'])
        print('Duración: ' + track['duration_ms']) 
        print('Número: ' + track['track_number'])
        print()
        i += 1


# Print del Requerimiento 1
def printAlbsYrs(control, albums, sample=3):
    size = lt.size(albums)
    if(albums):
        print('Se encontraron: ' + str(size) + ' albumes')
        print()
        print("Los", sample, "primeros albumes ordenados son:")
        i = 1
        while i <= sample:
            album = lt.getElement(albums, i)
            print('Nombre: ' + album['name'])
            print('Fecha: ' + album['release_date']) 
            print('Tipo: ' + album['album_type'])
            aa = referentes(control, "artists", "name", "id", album['artist_id'])
            print('Artista asociado: ' + str(aa) )
            print('Número de canciones: ' + album['total_tracks'])
            print()
            i += 1
        print("Los", sample, "ultimos albumes ordenados son:")
        i = size - sample
        while i < size:
            album = lt.getElement(albums, i)
            print('Nombre: ' + album['name'])
            print('Fecha: ' + album['release_date']) 
            print('Tipo: ' + album['album_type'])
            aa = referentes(control, "artists", "name", "id", album['artist_id'])
            print('Artista asociado: ' + str(aa) )
            print('Número de canciones: ' + album['total_tracks'])
            print()
            i += 1
    else:
        print("No se encontraron libros.\n")
    

# Print del Requerimiento 2
def printPopArts(control, sort_artists, sample=3):
    size = lt.size(sort_artists)
    print('Se encontraron: ' + str(size) + ' artistas')
    if size <= sample*2:
        print("Los", size, "artistas ordenados son:")
        for artist in lt.iterator(sort_artists):
            print('Nombre: ' + artist['name']) 
            print('Popularidad: ' + artist['artist_popularity'])
            print('Seguidores: ' + artist['followers'])
            print('Géneros: ' + artist['genres'])
            cr = referentes(control, "tracks", "name", "id", artist['track_id'])
            print('Canción referente: ' + str(cr) )
            print()
    else:
        print("Los", sample, "primeros artistas ordenados son:")
        i = 1
        while i <= sample:
            artist = lt.getElement(sort_artists, i)
            print('Nombre: ' + artist['name']) 
            print('Popularidad: ' + artist['artist_popularity'])
            print('Seguidores: ' + artist['followers'])
            print('Géneros: ' + artist['genres'])
            cr = referentes(control, "tracks", "name", "id", artist['track_id'])
            print('Canción referente: ' + str(cr) )
            print()
            i += 1
        print("Los", sample, "ultimos artistas ordenados son:")
        i = size - sample
        while i < size:
            artist = lt.getElement(sort_artists, i)
            print('Nombre: ' + artist['name']) 
            print('Popularidad: ' + artist['artist_popularity'])
            print('Seguidores: ' + artist['followers'])
            print('Géneros: ' + artist['genres'])
            cr = referentes(control, "tracks", "name", "id", artist['track_id'])
            print('Canción referente: ' + str(cr) )
            print()
            i += 1


# Print del Requerimiento 3
def printPopTras(control, sort_tracks, sample=3):
    size = lt.size(sort_tracks)
    print('Se encontraron: ' + str(size) + ' canciones')
    if size <= sample*2:
        print("Las", size, "canciones ordenados son:")
        for track in lt.iterator(sort_tracks):
            print('Nombre: ' + track['name']) 
            na = referentes(control, "albums", "name", "id", track['album_id'])
            print('Album al que pertenece: ' + str(na) )
            ai = referentes(control, "artists", "name", "id", track['artists_id'])
            print('Artista asociado: ' + str(ai) )
            print('Popularidad: ' + track['popularity'])
            print('Duración: ' + track['duration_ms'])
            print('Enlace externo de Spotify: ' + track['href'])
            if ( track['lyrics'] == "" ) :
                print("La letra de esta canción no está disponible")
            else:
                print("La letra está disponible, pero no se va a imprimir")
            print()
    else:
        print("Las", sample, "primeras canciones ordenados son:")
        i = 1
        while i <= sample:
            track = lt.getElement(sort_tracks, i)
            print('Nombre: ' + track['name']) 
            na = referentes(control, "albums", "name", "id", track['album_id'])
            print('Album al que pertenece: ' + str(na) )
            ai = referentes(control, "artists", "name", "id", track['artists_id'])
            print('Artista asociado: ' + str(ai) )
            print('Popularidad: ' + track['popularity'])
            print('Duración: ' + track['duration_ms'])
            print('Enlace externo de Spotify: ' + track['href'])
            if ( track['lyrics'] == "" ) :
                print("La letra de esta canción no está disponible")
            else:
                print("La letra está disponible, pero no se va a imprimir")
            print()
            i += 1
        print("Las", sample, "ultimas canciones ordenados son:")
        i = size - sample
        while i < size:
            track = lt.getElement(sort_tracks, i)
            print('Nombre: ' + track['name']) 
            na = referentes(control, "albums", "name", "id", track['album_id'])
            print('Album al que pertenece: ' + str(na) )
            ai = referentes(control, "artists", "name", "id", track['artists_id'])
            print('Artista asociado: ' + str(ai) )
            print('Popularidad: ' + track['popularity'])
            print('Duración: ' + track['duration_ms'])
            print('Enlace externo de Spotify: ' + track['href'])
            if ( track['lyrics'] == "" ) :
                print("La letra de esta canción no está disponible")
            else:
                print("La letra está disponible, pero no se va a imprimir")
            print()
            i += 1

# Print del Requerimiento 4
def printMarkTracks(control, answer):

    track = lt.getElement(answer, 1)
    print('Nombre: ' + track["name"])
    an = referentes(control, "albums", "name", "id", track['album_id'])
    print('Album: ' + str(an))
    print('Popularidad: ' + track['popularity'])
    print('Duración:' + track['duration_ms'])
    print('Canciones: ' + track["preview_url"])
    if ( track['lyrics'] == "" ) :
        print("La letra de esta canción no está disponible")
    else:
        print("La letra está disponible, pero no se va a imprimir")
    print()





# Print del Requerimiento 5
def printArtAlbs(control, answer, artName, sample=3):
    albs = [" sencillos", " compliaciones", " albumes"]
    for x in range(3):
        size = lt.size(answer[x])
        if (size == 0):
            print('Este artista no cuenta con' + albs[x])
            print()
        else:
            print('Se encontraron: ' + str(size) + albs[x])
            if size <= sample*2:
                print("Los " + str(size) + albs[x] + " ordenados son:")
                for a in lt.iterator(answer[x]):
                    print('Nombre: ' + a['name'])
                    print('Artista asociado: ' + artName)
                    print('Fecha: ' + a['release_date'])
                    print('Tipo: ' + a["album_type"])
                    print('Canciones: ' + a["total_tracks"])
                    print()
            else:
                print("Los", sample, "primeros" + albs[x] + " ordenados son:")
                i = 1
                while i <= sample:
                    a = lt.getElement(answer[x], i)
                    print('Nombre: ' + a['name'])
                    print('Artista asociado: ' + artName)
                    print('Fecha: ' + a['release_date'])
                    print('Tipo: ' + a["album_type"])
                    print('Canciones: ' + a["total_tracks"])
                    print()
                    i += 1
                print("Los", sample, "ultimos" + albs[x] + " ordenados son:")
                i = size - sample
                while i < size:
                    a = lt.getElement(answer[x], i)
                    print('Nombre: ' + a['name'])
                    print('Artista asociado: ' + artName)
                    print('Fecha: ' + a['release_date'])
                    print('Tipo: ' + a["album_type"])
                    print('Canciones: ' + a["total_tracks"])
                    print()
                    i += 1
            print("De entre los" + albs[x] + ", la canción más popular es:")
            album = lt.getElement(answer[x], 1)
            track = controller.ref(control, "tracks", "id", album['track_id'])
            print('Nombre: ' + track["name"])
            ai = referentes(control, "artists", "name", "id", track['artists_id'])
            print('Artista(s): ' + str(ai))
            print('Popularidad: ' + track['popularity'])
            print('Duración:' + track['duration_ms'])
            print('Canciones: ' + track["preview_url"]) 
            print()

    
        
            
        





# Menu de opciones
def printMenu():
    print("Bienvenido")
    print("1- Inicializar Catálogo")
    print("2- Cargar información en el catálogo")
    print("3- Consultar los albumes de un año")
    print("4- Consultar artistas por popularidad")
    print("5- Consultar canciones por popularidad")
    print("6- Consultar canciones por territorio")
    print("7- Consultar discografía por artista")
    print("0- Salir")


# ===================================
# Funciones de inicializacion
# ===================================

def loadData(catalog):
    controller.loadData(catalog)

ctrlr = None


# ===================================
# Menu principal principal
# ===================================

while True:
    printMenu()
    inputs = input('Seleccione una opción para continuar\n')

    if int(inputs[0]) == 1:
        print("Inicializando Catálogo ....")
        ctrlr = newController()
        print()

    elif int(inputs[0]) == 2:
        # TODO: modificaciones para observar el tiempo y memoria
        print("Cargando información de los archivos ....")
        answer = controller.loadData(ctrlr)
        catalog = ctrlr['model']
        print('Artistas cargados: ' + str(controller.artistsSize(catalog)))
        print('Albumes cargados: ' + str(controller.albumsSize(catalog)))
        print('Canciones cargadas: ' + str(controller.tracksSize(catalog)))
        print('Años cargados: ' + str(controller.yearsSize(catalog)))
        print("Tiempo [ms]: ", f"{answer[0]:.3f}", "||",
              "Memoria [kB]: ", f"{answer[1]:.3f}")
        print()
        printDatosCargados(catalog)
        print()
        print()

    elif int(inputs[0]) == 3:
        number = input("Buscando albumes del año?: ")
        number = int(number)
        answer = controller.sortByYear(ctrlr, number)
        print("Tiempo [ms]: ", f"{answer[1]:.3f}", "||",
              "Memoria [kB]: ", f"{answer[2]:.3f}")
        print()
        printAlbsYrs(ctrlr, answer[0])
        print()
        print()

    elif int(inputs[0]) == 4:
        number = input("Buscando artistas de popularidad?: ")
        number = float(number)
        answer = controller.sortByPopularity(ctrlr, number, "rqrmnt2")
        print("Tiempo [ms]: ", f"{answer[1]:.3f}", "||",
              "Memoria [kB]: ", f"{answer[2]:.3f}")
        print()
        printPopArts(ctrlr, answer[0])
        print()
        print()

    elif int(inputs[0]) == 5:
        number = input("Buscando canciones de popularidad?: ")
        number = float(number)
        answer = controller.sortByPopularity(ctrlr, number, "rqrmnt3")
        print("Tiempo [ms]: ", f"{answer[1]:.3f}", "||",
              "Memoria [kB]: ", f"{answer[2]:.3f}")
        print()
        printPopTras(ctrlr, answer[0])
        print()
        print()
        
    elif int(inputs[0]) == 6:

        art = input("Indigue el nombre del artista: ")
        ter = input("Indigue el nombre del territorio: ")

        answer = controller.sortByTerritory(ctrlr, art, ter)
        print("Tiempo [ms]: ", f"{answer[2]:.3f}", "||",
              "Memoria [kB]: ", f"{answer[3]:.3f}")
            
        print("Albumes disponibles del artista en el territorio: " + str(answer[0]))
        printMarkTracks(ctrlr, answer[1])

    elif int(inputs[0]) == 7:

        art = input("Indigue el nombre del artista: ")
        answer = controller.sortByAlbums(ctrlr, art)
        print("Tiempo [ms]: ", f"{answer[1]:.3f}", "||",
              "Memoria [kB]: ", f"{answer[2]:.3f}")
        print()
        printArtAlbs(ctrlr, answer[0], art)
        print()
        print()

    elif int(inputs[0]) == 0:
        break

    else:
        continue
sys.exit(0)

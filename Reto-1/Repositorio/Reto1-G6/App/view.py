"""
 * Copyright 2020, Departamento de sistemas y Computación, Universidad
 * de Los Andes
 *
 *
 * Desarrolado para el curso ISIS1225 - Estructuras de Datos y Algoritmos
 *
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along withthis program.  If not, see <http://www.gnu.org/licenses/>.
 """

import config as cf
import sys
import controller
import model
from DISClib.ADT import list as lt
assert cf
import csv


# Configuraciones para superar límites de recursión y lectura CSV

default_limit = 1000
sys.setrecursionlimit(default_limit*10)
csv.field_size_limit(2147483647)

default_limit = 1000
sys.setrecursionlimit(default_limit*100)



"""
La vista se encarga de la interacción con el usuario
Presenta el menu de opciones y por cada seleccion
se hace la solicitud al controlador para ejecutar la
operación solicitada
"""


def newController():
    """
    Se crea una instancia del controlador
    """
    control = controller.newController()
    return control


def printMenu():
    print("Bienvenido")
    print("1- Cargar información en el catálogo")
    print("2- Listar los álumes en un periodo de tiempo")
    print("3- Encontrar los artistas más populares")
    print("4- Clasificar las conciones por popularidad")
    print("5- Encontrar la canció más popular de un artista")
    print("6- Encontrar la discografía de un artista")
    print("7- Clasificar las canciones co mayor distribución")
    print("0- Salir")
    print("Se recomienda cargar la información antes que nada :)")








def loadData():
    """
    Solicita al controlador que cargue los datos en el modelo
    """
    artists, albums, tracks, ular3, ulal3, ultr3  = controller.loadData(control)
    return artists, albums, tracks, ular3, ulal3, ultr3





def referentes(control, lista, busqueda, tipo, referencia):
    encontrado = controller.referentes(control, lista, busqueda, tipo, referencia)
    return encontrado

    



# Print del Requerimiento 1
def printSortedAlbums(control, sort_albums, sample=3):

    size = lt.size(sort_albums)
    if size <= sample*2:
        print("Los", size, "albumes ordenados son:")
        for album in lt.iterator(sort_albums):
            print('Nombre: ' + album['name'])
            print('Fecha: ' + album['release_date']) 
            print('Tipo: ' + album['album_type'])
            aa = referentes(control, "artists", "name", "id", album['artist_id'])
            print('Artista asociado: ' + str(aa) )
            print('Número de canciones: ' + album['total_tracks'])
            print()
    else:
        print("Los", sample, "primeros albumes ordenados son:")
        i = 1
        while i <= sample:
            album = lt.getElement(sort_albums, i)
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
            album = lt.getElement(sort_albums, i)
            print('Nombre: ' + album['name'])
            print('Fecha: ' + album['release_date']) 
            print('Tipo: ' + album['album_type'])
            aa = referentes(control, "artists", "name", "id", album['artist_id'])
            print('Artista asociado: ' + str(aa) )
            print('Número de canciones: ' + album['total_tracks'])
            print()
            i += 1


# Print del Requerimiento 2
def printSortedArtists(control, sort_artists, sample=3):

    size = lt.size(sort_artists)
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
def printSortedTracks(control, sort_tracks, sample=3):

    size = lt.size(sort_tracks)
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
            print()
            i += 1



def printTracksArtist(control, lasTracks, numAlbumes):

    print("Cantidad de albumes asociados al artista: " + str(numAlbumes))
    canción = lt.getElement(lasTracks, 1)
    print("Características de la canción más popular: ")
    print("Nombre: " + canción["name"])
    # print("Fecha de publicación: " + canción["release_date"])
    print("Tiempo de duración: " + canción["duration_ms"])
    print("Popularidad" + canción["popularity"])
    print("Enlace de la canción: " + canción["preview_url"])
    print("Letra" + canción["lyrics"])
    





















def evaluar_menu( control ):
    while True:
        printMenu()
        inputs = input('Seleccione una opción para continuar\n')

        if int(inputs[0]) == 1:
            print("Los datos ya estan cargados.")
            print()
            print()


        elif int(inputs[0]) == 2:
            limInf = input("Indigue el año inicial del periodo (con formato AAAA): ")
            limSup = input("Indigue el año final del periodo (con formato AAAA): ")
            resultado, tiempo = controller.yearRange(control, int(limInf), int(limSup))
            t = f"{tiempo:.3f}"
            print("Delta tiempo:", str(t))
            print()
            printSortedAlbums(control, resultado)
            print()
            print()
            


        elif int(inputs[0]) == 3:
            while True:
                tamaño = input("Indique tamaño del ranking que quiere ver: ")
                cs = controller.checkSize(control, int(tamaño))
                if (cs == True):
                    break
                else:
                    print("No hay suficientes datos cargados para satisfacer un ranking de ese tamaño,")
                    print("revise la información de lo datos cargado e intente de nuevo.")

            resultado, tiempo = controller.topRanking(control, int(tamaño), "artists")
            t = f"{tiempo:.3f}"
            print("Delta tiempo:", str(t))
            print()
            printSortedArtists(control, resultado)
            print()
            print()
        


        elif int(inputs[0]) == 4:
            while True:
                tamaño = input("Indique tamaño del ranking que quiere ver: ")
                cs = controller.checkSize(control, int(tamaño))
                if (cs == True):
                    break
                else:
                    print("No hay suficientes datos cargados para satisfacer un ranking de ese tamaño,")
                    print("revise la información de lo datos cargado e intente de nuevo.")

            resultado, tiempo = controller.topRanking(control, int(tamaño), "tracks")
            t = f"{tiempo:.3f}"
            print("Delta tiempo:", str(t))
            print()
            printSortedTracks(control, resultado)
            print()
            print()



        elif int(inputs[0]) == 5:

            art = input("Indigue el nombre del artista: ")
            ter = input("Indigue el nombre del territorio: ")

            resultado, albs, tiempo = controller.tracksArtist(control, art, ter)
            
            t = f"{tiempo:.3f}"
            print("Delta tiempo:", str(t))
            print()
            printTracksArtist(control, resultado, albs)
            print()
            print()

        else:
            sys.exit(0)
        


while True:
    printMenu()
    print("")
    inputs = input('Seleccione una opción para continuar\n')

    if int(inputs[0]) == 1:

        # Se crea el controlador asociado a la vista
        control = newController()

        print("Cargando información de los archivos ....")
        art, alb, tra, ular, ulal, ultr = loadData()
        print('Artistas cargados: ' + str(art))
        print('Albumes cargados: ' + str(alb))
        print('Tracks cargados: ' + str(tra))
        print()
        print("Datos de los últimos tres artistas: " + str(ular))
        print("Datos de los últimos tres albumes: " + str(ulal))
        print("Datos de los últimos tres tracks: " + str(ultr))
        print()
        print()
        evaluar_menu(control)

    elif int(inputs[0]) == 0:
        sys.exit(0)
    
    else:
        print("Esa no es la opción de cargar la información, trate de nuevo >:(")
        print()
        print()
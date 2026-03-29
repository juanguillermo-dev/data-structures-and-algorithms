"""
 * Copyright 2020, Departamento de sistemas y Computación,
 * Universidad de Los Andes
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
 *
 * Contribuciones:
 *
 * Dario Correal - Version inicial
 """


from gettext import Catalog
from multiprocessing import context
from unittest import skip
from xml.dom.minidom import Element
import config as cf
from DISClib.ADT import list as lt
from DISClib.Algorithms.Sorting import insertionsort as ins
from DISClib.Algorithms.Sorting import selectionsort as sel
from DISClib.Algorithms.Sorting import shellsort as sh
assert cf

from datetime import date

import time





# Configuraciones para superar límites de recursión y lectura CSV
import sys, csv
default_limit = 1000
sys.setrecursionlimit(default_limit*10)
csv.field_size_limit(2147483647)



"""
Se define la estructura de un catálogo de videos. El catálogo tendrá dos listas, una para los videos, otra para las categorias de
los mismos.
"""

def newCatalog():
    """
    Inicializa el catálogo de libros. Crea una lista vacia para guardar
    todos los libros, adicionalmente, crea una lista vacia para los autores,
    una lista vacia para los generos y una lista vacia para la asociación
    generos y libros. Retorna el catalogo inicializado.
    """
    catalog = {'artists': None,
               'albums': None,
               'tracks': None}
    
    # print("Para seguir con el programa, por favor escoja el tipo de representación de lista\n" + 
    #       "(ARRAY_LIST o LINKED_LIST) con el que quiere cargar el catalogo de...")
    # npt1 = input("Artistas: ")
    # npt2 = input("Albumes: ")
    # npt3 = input("Tracks: ")


    catalog['artists'] = lt.newList("ARRAY_LIST", cmpfunction = compareartists)
    catalog['albums'] = lt.newList("ARRAY_LIST", cmpfunction = comparealbums)
    catalog['tracks'] = lt.newList("ARRAY_LIST", cmpfunction = comparetracks)

    



 
    return catalog



def addArtist(catalog, artist):
    lt.addLast(catalog["artists"], artist)
    return catalog

def addAlbum(catalog, album):
    lt.addLast(catalog["albums"], album)
    return catalog

def addTrack(catalog, track):
    lt.addLast(catalog["tracks"], track)
    return catalog




def artistSize(catalog):
    return lt.size(catalog['artists'])

def albumSize(catalog):
    return lt.size(catalog['albums'])

def trackSize(catalog):
    return lt.size(catalog['tracks'])




def artistUltimos(catalog, size):
    ults = lt.newList('ARRAY_LIST')
    artA = lt.getElement( catalog['artists'], size - 2 )
    artB = lt.getElement( catalog['artists'], size - 1 )
    artC = lt.getElement( catalog['artists'], size )
    lt.addLast( ults, artA )
    lt.addLast( ults, artB )
    lt.addLast( ults, artC )
    return ults

def albumUltimos(catalog, size):
    ults = lt.newList('ARRAY_LIST')
    albA = lt.getElement( catalog['albums'], size - 2 )
    albB = lt.getElement( catalog['albums'], size - 1 )
    albC = lt.getElement( catalog['albums'], size )
    lt.addLast( ults, albA )
    lt.addLast( ults, albB )
    lt.addLast( ults, albC )
    return ults

def trackUltimos(catalog, size):
    ults = lt.newList('ARRAY_LIST')
    traA = lt.getElement( catalog['tracks'], size - 2 )
    traB = lt.getElement( catalog['tracks'], size - 1 )
    traC = lt.getElement( catalog['tracks'], size )
    lt.addLast( ults, traA )
    lt.addLast( ults, traB )
    lt.addLast( ults, traC )
    return ults
    
    


def fecha(stringfecha):
    año = date.fromisoformat(stringfecha)
    return año.year




def compareartists(artistrating1, artists):
    if artistrating1 == artists["artist_popularity"]:
        return 0
    elif artistrating1 > artists["artist_popularity"]:
        return 1
    return -1

def comparealbums(albumdate1, albums):
    if albumdate1[0:3] == albums["release_date"][0:3]:
        return 0
    elif albumdate1[0:3] > albums["release_date"][0:3]:
        return 1
    return -1


def compareyear(album1, album2):
    return (float( fecha(album1["release_date"]) ) > float( fecha(album2["release_date"]) ))



def comparetracks(trackrating1, tracks):
    if trackrating1 == tracks["popularity"]:
        return 0
    elif trackrating1 > tracks["popularity"]:
        return 1
    return -1




def cmpArtistsByFollowers(artist1, artist2):
    return (float(artist1['followers']) > float(artist2['followers']))




def cmpAlbumsByDate(album1, album2):

    alb1 = album1['release_date'][:4]
    alb2 = album2['release_date'][:4]
    ret = None

    if ( ( alb1[0] != "1" ) and ( alb1[0] != "2" ) ) or ( ( alb2[0] != "1" ) and ( alb2[0] != "2" ) ):
        ret = False
    elif (int(alb1) < int(alb2)):
        ret = True
    else:
        ret = False

    return ret



def cmpPopFolNam(artist1, artist2):

    ret = None

    if ( float(artist1["artist_popularity"]) > float(artist2["artist_popularity"]) ):
        ret = True
    elif( float(artist1["artist_popularity"]) == float(artist2["artist_popularity"]) ):
        if ( float(artist1['followers']) > float(artist2['followers']) ):
            ret = True
        elif( float(artist1['followers']) == float(artist2['followers']) ):
            if ( artist1['name'] < artist2['name'] ):
                ret = True
            else:
                ret = False
        else:
            ret = False
    else:
        ret = False

    return ret




def cmpPopDurNam(track1, track2):

    ret = None

    if ( float(track1["popularity"]) > float(track2["popularity"]) ):
        ret = True
    elif( float(track1["popularity"]) == float(track2["popularity"]) ):
        if ( float(track1['duration_ms']) > float(track2['duration_ms']) ):
            ret = True
        elif( float(track1['duration_ms']) == float(track2['duration_ms']) ):
            if ( track1['name'] < track2['name'] ):
                ret = True
            else:
                ret = False
        else:
            ret = False
    else:
        ret = False

    return ret









def sortArtists(catalog, size):

    sub_list = lt.subList(catalog['artists'], 1, size)
    start_time = getTime()

    sorted_list = sh.sort(sub_list, cmpArtistsByFollowers)

    end_time = getTime()
    delta_time = deltaTime(start_time, end_time)
    return sorted_list, delta_time



def checkSize(catalog, size):
    if( lt.size(catalog['artists']) >= size ):
        return True 
    else:
        return False
    
def getTime():
    """
    devuelve el instante tiempo de procesamiento en milisegundos
    """
    return float(time.perf_counter()*1000)


def deltaTime(start, end):
    """
    devuelve la diferencia entre tiempos de procesamiento muestreados
    """
    elapsed = float(end - start)
    return elapsed



def referentes(catalog, lista, busqueda, tipo, referencia):

    if ( referencia[0] != "[" ):
        encontrado = None
        for x in (catalog[lista]["elements"]):
            if ( x[tipo] == referencia ):
                encontrado = x[busqueda]
                break
        return encontrado

    else: 
        ev = eval(referencia)
        encontrado = lt.newList("ARRAY_LIST")
        for ref in ev:
            x = referentes(catalog, lista, busqueda, tipo, ref)
            lt.addLast(encontrado, x)
        return encontrado["elements"]



def yearRange(catalog, limInf, limSup):

    start_time = getTime()
    sorted_list = sh.sort(catalog['albums'], cmpAlbumsByDate)
    
    rango = lt.newList("ARRAY_LIST")
    for album in sorted_list["elements"]:
        año = album["release_date"][:4]
        if ( año[0] != "1" ) and ( año[0] != "2" ) :
            continue
        elif ( int(año) >= limInf) and ( int(año) <= limSup) :
            lt.addLast(rango, album)
        elif ( int(album["release_date"][:4]) > limSup ):
            break
    
    end_time = getTime()
    delta_time = deltaTime(start_time, end_time)

    
    return rango, delta_time



def topRanking(catalog, tamaño, lista):

    start_time = getTime()

    if ( lista == "artists" ):
        sorted_list = sh.sort(catalog[lista], cmpPopFolNam)
    else:
        sorted_list = sh.sort(catalog[lista], cmpPopDurNam)

    end_time = getTime()
    delta_time = deltaTime(start_time, end_time)

    rank = lt.subList(sorted_list, 1, tamaño)
    
    return rank, delta_time





def elIsPresentTuneado(lista, valor):
    ret = False
    for x in lista:
        if ( x == valor ) :
            ret = True
            break
    return ret



   
def tracksArtist(catalog, art, ter):

    import pycountry

    artId = referentes(catalog, "artists", "id", "name", art)
    p = pycountry.countries.search_fuzzy(ter)
    pais = p[0].alpha_2

    start_time = getTime()


    albums = 0
    for album in catalog["albums"]["elements"]:
        if ( album["artist_id"] == artId ):
            albums += 1


    canciones = lt.newList("ARRAY_LIST")
    for track in catalog["tracks"]["elements"]:
        artistas = eval(track["artists_id"])
        disponibles = eval(track["available_markets"])
        if ( elIsPresentTuneado(artistas, artId) ):
            if ( elIsPresentTuneado(disponibles, pais) ):
                lt.addLast(canciones, track)

    

    organizadas = sh.sort(canciones, cmpPopDurNam)
    end_time = getTime()
    delta_time = deltaTime(start_time, end_time)

    return organizadas, albums, delta_time




def cmpnombres(albums, nombre):
    if albums["artist_id_name"]!=nombre:
        return False
    return True







# Lo que alcanzamos a hacer del requerimiento 5...
"""
def discArtist(catalog, artist):
    artist_id = referentes(catalog, "artists", "id", "name", artist)
    artist_albums=lt.newList()
    a=iter(albums for albums in catalog["albums"]["elements"]if albums["artist_id"]==artist_id)
    b=a
    while b!=None:
     b=next(a,None)
     lt.addFirst(artist_albums,b)
    artist_albums=(albums for albums in artist_albums["info"])
    songs=lt.newList("ARRAY_LIST",cmpPopDurNam)
    sencillos=0
    recopilacion=0
    tipo_album=0
    for album in artist_albums:
        song=referentes(catalog, "tracks", "name", "id", album["track_id"])
        lt.addFirst(songs, song)
        if album["album_type"]=="single":
            sencillos+=1
        elif album["album_type"]=="album":
            tipo_album+=1
        else:
            recopilacion+=1
    for song in songs:
        j=0
        i=lt.getElement(catalog["tracks"]["elements"], song)
        lt.changeInfo(songs,j, i )
        j+=1
    
    return songs, artist_albums, recopilacion, tipo_album, sencillos
"""



      

    










   

    
    






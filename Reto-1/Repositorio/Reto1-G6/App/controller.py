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
 """

import config as cf
import model
import csv



# Configuraciones para superar límites de recursión y lectura CSV
import sys, csv
default_limit = 1000
sys.setrecursionlimit(default_limit*10)
csv.field_size_limit(2147483647)




def newController():
    """
    Crea una instancia del modelo
    """
    control = {'model': None}
    control['model'] = model.newCatalog()
    return control


"""
El controlador se encarga de mediar entre la vista y el modelo.
"""

# Inicialización del Catálogo de libros

# Funciones para la carga de datos








# Funciones de ordenamiento

# Funciones de consulta sobre el catálogo

















# Funciones para la carga de datos


def loadData(control):
    """
    Carga los datos de los archivos y cargar los datos en la
    estructura de datos
    """
    catalog = control['model']

    artists, ultArts = loadArtists(catalog)
    albums, ultAlbs = loadAlbums(catalog)
    tracks, ultTras = loadTracks(catalog)



    return artists, albums, tracks, ultArts, ultAlbs, ultTras


def loadArtists(catalog):
    """
    Carga los libros del archivo.  Por cada libro se toman sus autores y por
    cada uno de ellos, se crea en la lista de autores, a dicho autor y una
    referencia al libro que se esta procesando.
    """
    artistsfile = cf.data_dir + 'spotify-artists-utf8-large.csv'
    input_file = csv.DictReader(open(artistsfile, encoding = 'utf-8'))
    for artist in input_file:
        model.addArtist(catalog, artist)

    returnA = model.artistSize(catalog)
    returnB = model.artistUltimos(catalog, returnA)
    return returnA, returnB



def loadAlbums(catalog):
    """
    Carga todos los tags del archivo y los agrega a la lista de tags
    """
    albumsfile = cf.data_dir + 'spotify-albums-utf8-large.csv'
    input_file = csv.DictReader(open(albumsfile, encoding = 'utf-8'))
    for album in input_file:
        model.addAlbum(catalog, album)

    returnA = model.albumSize(catalog)
    returnB = model.albumUltimos(catalog, returnA)
    return returnA, returnB



def loadTracks(catalog):
    """
    Carga la información que asocia tags con libros.
    """
    tracksfile = cf.data_dir + 'spotify-tracks-utf8-large.csv'
    input_file = csv.DictReader(open(tracksfile, encoding = 'utf-8'))
    for track in input_file:
        model.addTrack(catalog, track)

    returnA = model.trackSize(catalog)
    returnB = model.trackUltimos(catalog, returnA)
    return returnA, returnB






def checkSize(control, size):
    return model.checkSize(control['model'], size)



def sortArtists(control, size):
    """
    Ordena los libros por average_rating
    """
    return model.sortArtists(control['model'], size)



def yearRange(control, limInf, limSup):
    return model.yearRange(control['model'], limInf, limSup)


def topRanking(control, tamaño, lista):
    return model.topRanking(control['model'], tamaño, lista)



def referentes(control, lista, busqueda, tipo, referencia):
    return model.referentes(control["model"], lista, busqueda, tipo, referencia)


def tracksArtist(control, art, ter):
    return model.tracksArtist(control["model"], art, ter)

def discArtist (control, artist):
    return model.discArtist(control["model"], artist)




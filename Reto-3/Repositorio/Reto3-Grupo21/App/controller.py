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


def init():
    """
    Llama la funcion de inicializacion  del modelo.
    """
    # catalog es utilizado para interactuar con el modelo
    analyzer = model.newAnalyzer()
    return analyzer


def loadData(analyzer, fifafile):
    fifafile = cf.data_dir + fifafile
    input_file = csv.DictReader(open(fifafile, encoding="utf-8"),
                                delimiter=",")
    for player in input_file:
        model.addPlayer(analyzer, player)
    return analyzer






def clubJugadoresRecientes(analyzer, clubName):
    return model.clubJugadoresRecientes(analyzer, clubName)

def jugadoresPosDesPotSal(cont,
                          posicion,
                          liminfDesempeño,
                          limsupDesempeño,
                          liminfPotencial,
                          limsupPotencial,
                          liminfSalario,
                          limsupSalario):
    return model.jugadoresPosDesPotSal(cont,
                                       posicion,
                                       liminfDesempeño,
                                       limsupDesempeño,
                                       liminfPotencial,
                                       limsupPotencial,
                                       liminfSalario,
                                       limsupSalario)

def jugadoresTagWag(cont,
                    tagName,
                    liminfSalario,
                    limsupSalario):
    return model.jugadoresTagWag(cont,
                                 tagName,
                                 liminfSalario,
                                 limsupSalario)
        
def jugadoresCarNac(cont,
                    traitName,
                    liminfNacimiento,
                    limsupNacimiento):
    return model.jugadoresCarNac(cont,
                                 traitName,
                                 liminfNacimiento,
                                 limsupNacimiento)






# Inicialización del Catálogo de libros

# Funciones para la carga de datos

# Funciones de ordenamiento

# Funciones de consulta sobre el catálogo

def playersSize(analyzer):
    return model.playersSize(analyzer)


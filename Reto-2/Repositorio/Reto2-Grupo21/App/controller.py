
import time
import tracemalloc
import config as cf
import model
import csv

csv.field_size_limit(2147483647)

def newController():
    control = {'model': None}
    control['model'] = model.newCatalog()
    return control


# Funciones para la carga de datos

def loadData(ctrlr):

    tracemalloc.start()
    start_time = getTime()
    start_memory = getMemory()
    print("Empieza carga de datos...")
    loadArtists(ctrlr)
    print("Artistas cargados...")
    loadAlbums(ctrlr)
    print("Albumes cargados...")
    loadTracks(ctrlr)
    print("Canciones cargadas...")
    print("Termina carga de datos.")

    stop_memory = getMemory()
    stop_time = getTime()
    tracemalloc.stop()

    delta_time = deltaTime(stop_time, start_time)
    delta_memory = deltaMemory(stop_memory, start_memory)

    return delta_time, delta_memory



def loadArtists(ctrlr):
    artistsfile = cf.data_dir + 'spotify-artists-utf8-large.csv'
    input_file = csv.DictReader(open(artistsfile, encoding = 'utf-8'))
    for artist in input_file:
        model.addArtist(ctrlr['model'], artist)

def loadAlbums(ctrlr):
    albumsfile = cf.data_dir + 'spotify-albums-utf8-large.csv'
    input_file = csv.DictReader(open(albumsfile, encoding = 'utf-8'))
    for album in input_file:
        model.addAlbum(ctrlr['model'], album)

def loadTracks(ctrlr):
    tracksfile = cf.data_dir + 'spotify-tracks-utf8-large.csv'
    input_file = csv.DictReader(open(tracksfile, encoding = 'utf-8'))
    for track in input_file:
        model.addTrack(ctrlr['model'], track)








# Funciones de consulta sobre el catálogo

def ref(control, lista, tipo, referencia):
    return model.ref(control["model"], lista, tipo, referencia)

def referentes(control, lista, busqueda, tipo, referencia):
    return model.referentes(control["model"], lista, busqueda, tipo, referencia)

def artistsSize(ctlg):
    return model.artistsSize(ctlg)

def albumsSize(ctlg):
    return model.albumsSize(ctlg)

def tracksSize(ctlg):
    return model.tracksSize(ctlg)

def yearsSize(ctlg):
    return model.yearsSize(ctlg)






def sortByYear(ctrlr, year):

    albums = None
    tracemalloc.start()
    start_time = getTime()
    start_memory = getMemory()

    albums = model.sortByYear(ctrlr['model'], year)

    stop_memory = getMemory()
    stop_time = getTime()
    tracemalloc.stop()
    delta_time = deltaTime(stop_time, start_time)
    delta_memory = deltaMemory(stop_memory, start_memory)

    return albums, delta_time, delta_memory

def sortByPopularity(ctrlr, pop, variable):

    elements = None
    tracemalloc.start()
    start_time = getTime()
    start_memory = getMemory()

    elements = model.sortByPopularity(ctrlr['model'], pop, variable)

    stop_memory = getMemory()
    stop_time = getTime()
    tracemalloc.stop()
    delta_time = deltaTime(stop_time, start_time)
    delta_memory = deltaMemory(stop_memory, start_memory)

    return elements, delta_time, delta_memory

def sortByTerritory(ctrlr, art, ter):

    tracks = None
    tracemalloc.start()
    start_time = getTime()
    start_memory = getMemory()

    albNum, tracks = model.sortByTerritory(ctrlr['model'], art, ter)

    stop_memory = getMemory()
    stop_time = getTime()
    tracemalloc.stop()
    delta_time = deltaTime(stop_time, start_time)
    delta_memory = deltaMemory(stop_memory, start_memory)

    return albNum, tracks, delta_time, delta_memory

def sortByAlbums(ctrlr, art):

    albums = None
    tracemalloc.start()
    start_time = getTime()
    start_memory = getMemory()

    albums = model.sortByAlbums(ctrlr['model'], art)

    stop_memory = getMemory()
    stop_time = getTime()
    tracemalloc.stop()
    delta_time = deltaTime(stop_time, start_time)
    delta_memory = deltaMemory(stop_memory, start_memory)

    return albums, delta_time, delta_memory




# Funciones para medir tiempos de ejecucion

def getTime():
    return float(time.perf_counter()*1000)

def deltaTime(end, start):
    elapsed = float(end - start)
    return elapsed


# Funciones para medir la memoria utilizada

def getMemory():
    return tracemalloc.take_snapshot()

def deltaMemory(stop_memory, start_memory):
    memory_diff = stop_memory.compare_to(start_memory, "filename")
    delta_memory = 0.0
    # suma de las diferencias en uso de memoria
    for stat in memory_diff:
        delta_memory = delta_memory + stat.size_diff
    # de Byte -> kByte
    delta_memory = delta_memory/1024.0
    return delta_memory

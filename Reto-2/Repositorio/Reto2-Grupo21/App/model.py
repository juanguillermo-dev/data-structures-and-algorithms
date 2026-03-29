
from unicodedata import name
import config as cf
from DISClib.ADT import list as lt
from DISClib.ADT import map as mp
from DISClib.DataStructures import mapentry as me
from DISClib.Algorithms.Sorting import shellsort as sa
assert cf


# ==============================
# Construccion de modelos
# ==============================


def newCatalog():
   
    catalog = {'artists': None,
               'albums': None,
               'tracks': None,
               'years': None,
               'popularities': None,
               'artAlbsTras': None}
    
 
    catalog['artists'] = lt.newList("ARRAY_LIST", cmpfunction = compareartists)
    catalog['albums'] = lt.newList("ARRAY_LIST", cmpfunction = comparealbums)
    catalog['tracks'] = lt.newList("ARRAY_LIST", cmpfunction = comparetracks)

    catalog['years'] = mp.newMap(100,
                                 maptype='PROBING',
                                 loadfactor=0.5,
                                 comparefunction=compareMaps)
    
    catalog['popularities'] = mp.newMap(100,
                                 maptype='PROBING',
                                 loadfactor=0.5,
                                 comparefunction=compareMaps)


    catalog['artAlbsTras'] = mp.newMap(1270,
                                 maptype='PROBING',
                                 loadfactor=0.5,
                                 comparefunction=compareMaps)
    
    
    return catalog

# Funciones para creacion de datos



def newYear(pubyear):
    entry = {'year': "", "albums": None}
    entry['year'] = pubyear
    entry['albums'] = lt.newList('SINGLE_LINKED', compareYears)
    return entry

def newPop(pplrt):
    entry = {'popularity': "", "artists": None, "tracks": None}
    entry['popularity'] = pplrt
    entry['artists'] = lt.newList('SINGLE_LINKED', compareartists)
    entry['tracks'] = lt.newList('SINGLE_LINKED', comparetracks)
    return entry

def newArts(id):
    entry = {'idArt': "", "singles": None, "compilations": None, "albums": None, "tracks": None}
    entry['idArt'] = id
    entry['singles'] = lt.newList('SINGLE_LINKED', comparealbums)
    entry['compilations'] = lt.newList('SINGLE_LINKED', comparealbums)
    entry['albums'] = lt.newList('SINGLE_LINKED', comparealbums)
    entry['tracks'] = lt.newList('SINGLE_LINKED', comparealbums)
    return entry



# Funciones para agregar informacion al catalogo

def addArtist(catalog, artist):
    lt.addLast(catalog["artists"], artist)
    addPop(catalog, artist, "art")

def addAlbum(catalog, album):
    lt.addLast(catalog["albums"], album)
    addAlbumYear(catalog, album)
    addArts(catalog, album, "alb")

def addTrack(catalog, track):
    lt.addLast(catalog["tracks"], track)
    addPop(catalog, track, "tra")
    addArts(catalog, track, "tra")


def addAlbumYear(catalog, album):
    years = catalog['years']
    pubyear = album["release_date"][:4]
    if ( pubyear[0] != "1" ) and ( pubyear[0] != "2" ) :
        pubyear = 0
    pubyear = int(pubyear)
    existyear = mp.contains(years, pubyear)
    if existyear:
        entry = mp.get(years, pubyear)
        year = me.getValue(entry)
    else:
        year = newYear(pubyear)
        mp.put(years, pubyear, year)
    lt.addLast(year['albums'], album)

def addPop(catalog, element, variable):
    if ( variable == "art" ) :
        popularities = catalog['popularities']
        pplrt = element["artist_popularity"]
        pplrt = float(pplrt)
        existpop = mp.contains(popularities, pplrt)
        if existpop:
            entry = mp.get(popularities, pplrt)
            pop = me.getValue(entry)
        else:
            pop = newPop(pplrt)
            mp.put(popularities, pplrt, pop)
        lt.addLast(pop['artists'], element)
    else:
        popularities = catalog['popularities']
        pplrt = element["popularity"]
        pplrt = float(pplrt)
        existpop = mp.contains(popularities, pplrt)
        if existpop:
            entry = mp.get(popularities, pplrt)
            pop = me.getValue(entry)
        else:
            pop = newPop(pplrt)
            mp.put(popularities, pplrt, pop)
        lt.addLast(pop['tracks'], element)

def addArts(catalog, element, variable):
    if ( variable == "alb" ) :
        ids = catalog['artAlbsTras']
        id = element["artist_id"]
        existId = mp.contains(ids, id)
        if existId:
            entry = mp.get(ids, id)
            i = me.getValue(entry)
        else:
            i = newArts(id)
            mp.put(ids, id, i)
        lt.addLast( i[ element["album_type"] + 's' ], element )
    else:
        ids = catalog['artAlbsTras']
        id_list = eval(element["artists_id"])
        for id in id_list:
            existId = mp.contains(ids, id)
            if existId:
                entry = mp.get(ids, id)
                i = me.getValue(entry)
            else:
                i = newArts(id)
                mp.put(ids, id, i)
            lt.addLast(i['tracks'], element)
    
    


# ==============================
# Funciones de consulta
# ==============================







def ref(catalog, lista, tipo, referencia):

    if ( referencia[0] != "[" ):
        encontrado = None
        for x in lt.iterator(catalog[lista]):
            if ( x[tipo] == referencia ):
                encontrado = x
                break
        return encontrado

    else: 
        ev = eval(referencia)
        encontrado = lt.newList("ARRAY_LIST")
        for rf in ev:
            x = ref(catalog, lista, tipo, rf)
            lt.addLast(encontrado, x)
        return encontrado["elements"]

def referentes(catalog, lista, busqueda, tipo, referencia):
    if ( referencia[0] != "[" ):
        encontrado = None
        for x in lt.iterator(catalog[lista]):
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

def elIsPresentTuneado(lista, valor):
    ret = False
    for x in lista:
        if ( x == valor ) :
            ret = True
            break
    return ret



def artistsSize(catalog):
    return lt.size(catalog['artists'])

def albumsSize(catalog):
    return lt.size(catalog['albums'])

def tracksSize(catalog):
    return lt.size(catalog['tracks'])

def yearsSize(catalog):
    return lt.size(catalog['years'])











def sortByYear(catalog, year):
    organized_list = None
    year_mp = mp.get(catalog['years'], year)
    if year_mp:
        albums_year = me.getValue(year_mp)["albums"]
        organized_list = sa.sort(albums_year, alphabetical)
    return organized_list

def sortByPopularity(catalog, pop, variable):
    organized_list = None
    if (variable == "rqrmnt2"):
        popArt_mp = mp.get(catalog['popularities'], pop)
        if popArt_mp:
            art_pop = me.getValue(popArt_mp)["artists"]
            organized_list = sa.sort(art_pop, alphabetical)
    else:
        popTra_mp = mp.get(catalog['popularities'], pop)
        if popTra_mp:
            tra_pop = me.getValue(popTra_mp)["tracks"]
            organized_list = sa.sort(tra_pop, cmpPopDurNam)
    return organized_list

def sortByTerritory(catalog, art, ter):

    albNum = 0
    tracks_list = None
    idArt = referentes(catalog, "artists", "id", "name", art)
    artist_mp = mp.get(catalog['artAlbsTras'], idArt)

    if artist_mp:
        artSin = me.getValue(artist_mp)["singles"]
        for alb in lt.iterator(artSin):
            markets = eval(alb['available_markets'])
            if elIsPresentTuneado(markets, ter) :
                albNum += 1
        artCom = me.getValue(artist_mp)["compilations"]
        for alb in lt.iterator(artCom):
            markets = eval(alb['available_markets'])
            if elIsPresentTuneado(markets, ter) :
                albNum += 1
        artAlb = me.getValue(artist_mp)["albums"]
        for alb in lt.iterator(artAlb):
            markets = eval(alb['available_markets'])
            if elIsPresentTuneado(markets, ter) :
                albNum += 1


        disponibles = lt.newList("ARRAY_LIST")
        artist_tracks = me.getValue(artist_mp)["tracks"]
        print(lt.size(artist_tracks))
        for track in lt.iterator(artist_tracks):
            markets = eval(track['available_markets'])
            if ( type(markets) == str) :
                markets = eval(markets)
            if elIsPresentTuneado(markets, ter) :
                lt.addLast(disponibles, track)
        tracks_list = sa.sort(disponibles, cmpPopDurNam)

    return albNum, tracks_list


def sortByAlbums(catalog, art):
    orgSin = None
    orgCom = None
    orgAlb = None
    idArt = referentes(catalog, "artists", "id", "name", art)
    artist_mp = mp.get(catalog['artAlbsTras'], idArt)
    if artist_mp:
        artSin = me.getValue(artist_mp)["singles"]
        orgSin = sa.sort(artSin, alphabetical)
        artCom = me.getValue(artist_mp)["compilations"]
        orgCom = sa.sort(artCom, alphabetical)
        artAlb = me.getValue(artist_mp)["albums"]
        orgAlb = sa.sort(artAlb, alphabetical)
    return orgSin, orgCom, orgAlb















# ==============================
# Funciones de Comparacion
# ==============================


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

def comparetracks(trackrating1, tracks):
    if trackrating1 == tracks["popularity"]:
        return 0
    elif trackrating1 > tracks["popularity"]:
        return 1
    return -1

def compareMaps(keyname, value):
   
    valueEntry = me.getKey(value)
    if (keyname == valueEntry):
        return 0
    elif (keyname > valueEntry):
        return 1
    else:
        return -1

def compareYears(year1, year2):
    if (int(year1) == int(year2)):
        return 0
    elif (int(year1) > int(year2)):
        return 1
    else:
        return 0

def alphabetical(element1, element2):
    return (element1['name'].lower()) < (element2['name'].lower())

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









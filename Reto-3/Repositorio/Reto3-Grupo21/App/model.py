
from turtle import position
import config as cf
from DISClib.ADT import list as lt
from DISClib.ADT import map as mp
from DISClib.ADT import orderedmap as om
from DISClib.DataStructures import mapentry as me
from DISClib.Algorithms.Trees import traversal as rc
from DISClib.Algorithms.Sorting import shellsort as sa
import datetime
assert cf


def newAnalyzer():

    analyzer = {'players': None, 
                'clubIndex': None,
                'positionIndex': None,
                'tagIndex': None,
                'traitIndex': None}

    analyzer['players'] = lt.newList('ARRAY_LIST', compareIds)

    analyzer['clubIndex'] = mp.newMap(100,
                                 maptype='PROBING',
                                 loadfactor=0.5,
                                 comparefunction=compareMaps)

    analyzer['positionIndex'] = mp.newMap(100,
                                 maptype='PROBING',
                                 loadfactor=0.5,
                                 comparefunction=compareMaps)
                            
    analyzer['tagIndex'] = mp.newMap(100,
                                 maptype='PROBING',
                                 loadfactor=0.5,
                                 comparefunction=compareMaps)

    analyzer['traitIndex'] = mp.newMap(100,
                                 maptype='PROBING',
                                 loadfactor=0.5,
                                 comparefunction=compareMaps)

    return analyzer


# Funciones para agregar informacion al catalogo

def addPlayer(analyzer, player):

    lt.addLast(analyzer['players'], player)
    addClub(analyzer, player)
    addPosition(analyzer, player)
    addTrait(analyzer, player)
    addTag(analyzer, player)

    return analyzer




def newClub(clubName):
    entry = {'club': "", 'dateIndex': None}
    entry['club'] = clubName
    entry['dateIndex'] = om.newMap(omaptype='RBT',comparefunction=compareDates)
    return entry

def newDate(joinDate):
    entry = {'date': None, 'players': None}
    entry['date'] = joinDate
    entry['players'] = lt.newList('ARRAY_LIST', compareYears)
    return entry


def newPosition(positionName):
    entry = {'position': "", 'desIndex': None, 'potIndex': None, 'salIndex': None}
    entry['position'] = positionName
    entry['desIndex'] = om.newMap(omaptype='RBT',comparefunction=compareInts)
    entry['potIndex'] = om.newMap(omaptype='RBT',comparefunction=compareInts)
    entry['salIndex'] = om.newMap(omaptype='RBT',comparefunction=compareFloats)
    return entry

def newPosDes(desempeño):
    entry = {'desempeño': None, 'players': None}
    entry['desempeño'] = desempeño
    entry['players'] = lt.newList('ARRAY_LIST', compareYears)
    return entry

def newPosPot(potencial):
    entry = {'potencial': None, 'players': None}
    entry['potencial'] = potencial
    entry['players'] = lt.newList('ARRAY_LIST', compareYears)
    return entry

def newPosSal(salario):
    entry = {'salario': None, 'players': None}
    entry['salario'] = salario
    entry['players'] = lt.newList('ARRAY_LIST', compareYears)
    return entry


def newTag(tagName):
    entry = {'tag': "", 'wageIndex': None}
    entry['trait'] = tagName
    entry['wageIndex'] = om.newMap(omaptype='RBT',comparefunction=compareFloats)
    return entry

def newWage(wage):
    entry = {'wage': None, 'players': None}
    entry['wage'] = wage
    entry['players'] = lt.newList('ARRAY_LIST', compareYears)
    return entry


def newTrait(traitName):
    entry = {'trait': "", 'birthIndex': None}
    entry['trait'] = traitName
    entry['birthIndex'] = om.newMap(omaptype='RBT',comparefunction=compareDates)
    return entry

def newBirth(birthDate):
    entry = {'birth': None, 'players': None}
    entry['birth'] = birthDate
    entry['players'] = lt.newList('ARRAY_LIST', compareYears)
    return entry



def addClub(catalog, player):
    clubs = catalog['clubIndex']
    clubName = player["club_name"]
    clubExists = mp.contains(clubs, clubName)
    if clubExists:
        entry = mp.get(clubs, clubName)
        club = me.getValue(entry)
    else:
        club = newClub(clubName)
        mp.put(clubs, clubName, club)
    addClubDate(club, player)

def addClubDate(club, player):
    clubDates = club['dateIndex']
    joinDate = player['club_joined']
    dateExists = om.contains(clubDates, joinDate)
    if dateExists:
        entry = mp.get(clubDates, joinDate)
        date = me.getValue(entry)
    else:
        date = newDate(joinDate)
        mp.put(clubDates, joinDate, date)
    lt.addLast(date['players'], player)
 

def addPosition(catalog, player):
    positions = catalog['positionIndex']
    pstns = player['player_positions'].split(", ")
    for positionName in pstns:
        positionExists = mp.contains(positions, positionName)
        if positionExists:
            entry = mp.get(positions, positionName)
            position = me.getValue(entry)
        else:
            position = newPosition(positionName)
            mp.put(positions, positionName, position)
        addDesPotSal(position, player)

def addDesPotSal(position, player):
    posDes = position['desIndex']
    posPot = position['potIndex']
    posSal = position['salIndex']
    desempeño = player['overall']
    potencial = player['potential']
    salario = player['wage_eur']
    desExists = om.contains(posDes, desempeño)
    potExists = om.contains(posPot, potencial)
    salExists = om.contains(posSal, salario)
    if desExists:
        entry = mp.get(posDes, desempeño)
        des = me.getValue(entry)
    else:
        des = newPosDes(desempeño)
        mp.put(posDes, desempeño, des)
    lt.addLast(des['players'], player)
    if potExists:
        entry = mp.get(posPot, potencial)
        pot = me.getValue(entry)
    else:
        pot = newPosPot(potencial)
        mp.put(posPot, potencial, pot)
    lt.addLast(pot['players'], player)
    if salExists:
        entry = mp.get(posSal, salario)
        sal = me.getValue(entry)
    else:
        sal = newPosSal(salario)
        mp.put(posSal, salario, sal)
    lt.addLast(sal['players'], player)


def addTag(catalog, player):
    tags = catalog['tagIndex']
    tgs = player['player_tags'].split(", ")
    for tagName in tgs:
        tagExists = mp.contains(tags, tagName)
        if tagExists:
            entry = mp.get(tags, tagName)
            tag = me.getValue(entry)
        else:
            tag = newTag(tagName)
            mp.put(tags, tagName, tag)
        addTagWage(tag, player)

def addTagWage(tag, player):
    tagWages = tag['wageIndex']
    playerWage = player['wage_eur']
    wageExists = om.contains(tagWages, playerWage)
    if wageExists:
        entry = mp.get(tagWages, playerWage)
        wage = me.getValue(entry)
    else:
        wage = newWage(playerWage)
        mp.put(tagWages, playerWage, wage)
    lt.addLast(wage['players'], player)


def addTrait(catalog, player):
    traits = catalog['traitIndex']
    trts = player['player_traits'].split(", ")
    for traitName in trts:
        traitExists = mp.contains(traits, traitName)
        if traitExists:
            entry = mp.get(traits, traitName)
            trait = me.getValue(entry)
        else:
            trait = newTrait(traitName)
            mp.put(traits, traitName, trait)
        addTraitAge(trait, player)

def addTraitAge(trait, player):
    traitBirths = trait['birthIndex']
    birthDate = player['dob']
    birthExists = om.contains(traitBirths, birthDate)
    if birthExists:
        entry = mp.get(traitBirths, birthDate)
        birth = me.getValue(entry)
    else:
        birth = newBirth(birthDate)
        mp.put(traitBirths, birthDate, birth)
    lt.addLast(birth['players'], player)








# Construccion de modelos









# Funciones de consulta

def playersSize(analyzer):
    return lt.size(analyzer['players'])

def clubsHeight(analyzer):
    return om.height(analyzer['clubIndex'])




def clubJugadoresRecientes(analyzer, clubName):

    club = om.get(analyzer['clubIndex'], clubName)
    
    datesTree = me.getValue(club)['dateIndex']
    
    players = rc.inorder(datesTree)
    
    playersList = lt.newList('ARRAY_LIST')
    
    for x in lt.iterator(players):
        for player in lt.iterator(x['players']):
            lt.addLast(playersList, player)
    
    playersList = sa.sort(playersList, cmpClubPlayers)
    
    return playersList

def jugadoresPosDesPotSal(cont,
                          posicion,
                          liminfDesempeño,
                          limsupDesempeño,
                          liminfPotencial,
                          limsupPotencial,
                          liminfSalario,
                          limsupSalario):

    position = om.get(cont['positionIndex'], posicion)

    desTree = me.getValue(position)['desIndex']
    potTree = me.getValue(position)['potIndex']
    salTree = me.getValue(position)['salIndex']

    listA = lt.newList('ARRAY_LIST', compareDicts)
    listB = lt.newList('ARRAY_LIST', compareDicts)
    listC = lt.newList('ARRAY_LIST', compareDicts)

    rangoDesempeño = om.values(desTree, liminfDesempeño, limsupDesempeño)
    rangoPotencial = om.values(potTree, liminfPotencial, limsupPotencial)
    rangoSalario = om.values(salTree, liminfSalario, limsupSalario)

    for x in lt.iterator(rangoDesempeño):
        for player in lt.iterator(x['players']):
            lt.addLast(listA, player)
    
    for x in lt.iterator(rangoPotencial):
        for player in lt.iterator(x['players']):
            if lt.isPresent(listA, player):
                lt.addLast(listB, player)
    
    for x in lt.iterator(rangoSalario):
        for player in lt.iterator(x['players']):
            if lt.isPresent(listB, player):
                lt.addLast(listC, player)

    playersList = sa.sort(listC, cmpPositionPlayers)

    return playersList
     
def jugadoresTagWag(cont,
                    tagName,
                    liminfSalario,
                    limsupSalario):

    tag = om.get(cont['tagIndex'], tagName)

    wageTree = me.getValue(tag)['wageIndex']
    
    lista = lt.newList('ARRAY_LIST', compareDicts)
    
    rangoSalario = om.values(wageTree, liminfSalario, limsupSalario)

    for x in lt.iterator(rangoSalario):
        for player in lt.iterator(x['players']):
            lt.addLast(lista, player)

    playersList = sa.sort(lista, cmpTagPlayers)

    return playersList

def jugadoresCarNac(cont,
                    traitName,
                    liminfNacimiento,
                    limsupNacimiento):

    trait = om.get(cont['traitIndex'], traitName)
    
    birthsTree = me.getValue(trait)['birthIndex']
    
    players = rc.inorder(birthsTree)
    
    playersList = lt.newList('ARRAY_LIST')
    
    for x in lt.iterator(players):
        for player in lt.iterator(x['players']):
            rango = datetime.datetime.strptime(player['dob'], '%Y-%m-%d')
            if( (rango>=liminfNacimiento) and (rango<=limsupNacimiento) ):
                lt.addLast(playersList, player)
    
    playersList = sa.sort(playersList, cmpClubPlayers)
    
    return playersList
  

# Funciones utilizadas para comparar elementos dentro de una lista



# Funciones de ordenamiento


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

def compareIds(id1, id2):
    if (id1 == id2):
        return 0
    elif id1 > id2:
        return 1
    else:
        return -1

def compareInts(int1, int2):
    int1 = int(int1)
    int2 = int(int2)
    if (int1 == int2):
        return 0
    elif int1 > int2:
        return 1
    else:
        return -1

def compareFloats(float1, float2):
    float1 = float(float1)
    float2 = float(float2)
    if (float1 == float2):
        return 0
    elif float1 > float2:
        return 1
    else:
        return -1

def compareDicts(dict1, dict2):
    name1 = dict1['sofifa_id']
    name2 = dict2['sofifa_id']
    if (name1 == name2):
        return 0
    elif name1 > name2:
        return 1
    else:
        return -1

def compareDates(date1, date2):
    date1 = datetime.datetime.strptime(date1, '%Y-%m-%d')
    date2 = datetime.datetime.strptime(date2, '%Y-%m-%d')
    if (date1 == date2):
        return 0
    elif (date1 < date2):
        return 1
    else:
        return -1

def cmpClubPlayers(player1, player2):

    ret = None

    date1 = datetime.datetime.strptime(player1['club_joined'], '%Y-%m-%d')
    date2 = datetime.datetime.strptime(player2['club_joined'], '%Y-%m-%d')

    birth1 = datetime.datetime.strptime(player1['dob'], '%Y-%m-%d')
    birth2 = datetime.datetime.strptime(player2['dob'], '%Y-%m-%d')

    if ( date1 > date2 ):
        ret = True
    elif( date1 == date2 ):
        if ( float(player1['age']) > float(player2['age']) ):
            ret = True
        elif( float(player1['age']) == float(player2['age']) ):
            if ( birth1 < birth2 ):
                ret = True
            elif( birth1 == birth2 ):
                if ( player1['short_name'] < player2['short_name'] ):
                    ret = True
                else:
                    ret = False
            else:
                ret = False
        else:
            ret = False
    else:
        ret = False

    return ret

def cmpPositionPlayers(player1, player2):

    ret = None

    if( int(player1['overall']) > int(player2['overall']) ):
        ret = True
    elif( int(player1['overall']) == int(player2['overall']) ):
        if( int(player1['potential']) > int(player2['potential']) ):
            ret = True
        elif( int(player1['potential']) == int(player2['potential']) ):
            if( float(player1['wage_eur']) > float(player2['wage_eur']) ):
                ret = True
            elif( float(player1['wage_eur']) == float(player2['wage_eur']) ):
                if( int(player1['age']) > int(player2['age']) ):
                    ret = True
                elif( int(player1['age']) == int(player2['age']) ):
                    if( player1['short_name'] == player2['short_name'] ):
                        ret = True
                    else:
                        ret = False
                else:
                    ret = False
            else:
                ret = False
        else:
            ret = False
    else:
        ret = False

    return ret

def cmpTagPlayers(player1, player2):

    ret = None

    if( float(player1['wage_eur']) > float(player2['wage_eur']) ):
        ret = True
    elif( float(player1['wage_eur']) == float(player2['wage_eur']) ):
        if( int(player1['overall']) > int(player2['overall']) ):
            ret = True
        elif( int(player1['overall']) == int(player2['overall']) ):
            if( int(player1['potential']) > int(player2['potential']) ):
                ret = True
            elif( int(player1['potential']) == int(player2['potential']) ):
                if( (player1['long_name']) > (player2['long_name']) ):
                    ret = True
                else:
                    ret = False
            else:
                ret = False
        else:
            ret = False
    else:
        ret = False

    return ret
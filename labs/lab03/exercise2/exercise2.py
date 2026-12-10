# Lab 03 Exercise 2: Subway Station Hop Counter

def find_station(stations, name):

    for i in range (len(stations)):
        if stations[i] == name :
            return i

    return -1

def count_stops(stations, start, end):
    start_station = find_station(stations, start)
    end_station = find_station(stations, end)

    if start_station == -1 or end_station == -1 :
        return -1

    else :
        return end_station - start_station 
    

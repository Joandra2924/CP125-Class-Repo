# Lab 03 Exercise 5: Race Overtake Detector

def find_position(checkpoint, car):

    for i in range(len(checkpoint)):

        if checkpoint[i] == car :
            return i

def did_overtake(checkpoint1, checkpoint2, car1, car2):

    car1_check1 = find_position(checkpoint1, car1)
    car2_check1 = find_position(checkpoint1, car2)

    car1_check2 = find_position(checkpoint2, car1)
    car2_check2 = find_position(checkpoint2, car2)

    if car1_check1 > car2_check1 and car1_check2 < car2_check2 :
        return True

    return False
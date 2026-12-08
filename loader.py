from room import Room

def load_room_graph():
    rooms = dict()
    with open("TinyAdv.dat") as f:
        while True:
            line = f.readline().rstrip("\n").split('\t')
            if line == ['\n']:
                break
            print(line)

load_room_graph()
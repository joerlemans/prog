from room import Room

def load_room_graph():
    rooms = dict()
    with open("TinyAdv.dat") as f:
        for i in range(5):
            line = f.readline().split('\t')
            print(line)

load_room_graph()
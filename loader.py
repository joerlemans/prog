from room import Room

def load_room_graph():
    with open("TinyAdv.dat") as f:
        line = f.readline().split()
        print(line)  

load_room_graph()
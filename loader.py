from room import Room

def load_room_graph():
    with open("TinyAdv.dat") as f:
        
        line = f.readline().split('\t')
        Room()

load_room_graph()
from room import Room

def load_room_graph():
    with open("TinyAdv.dat") as f:
        while True:
            line = list(f.readline().split("/t"))
               

load_room_graph()
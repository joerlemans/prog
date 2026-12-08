from room import Room

def load_room_graph():
    rooms = dict()
    with open("TinyAdv.dat") as f:
        while True:
            line = f.readline().split('\t')
            if line == ['\n']:
                break
            line[-1] = line[-1].removesuffix("\n")
            print(line)

load_room_graph()
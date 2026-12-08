from room import Room

def load_room_graph():
    rooms = dict()
    with open("TinyAdv.dat") as f:
        while True:
            line = f.readline().split('\t')
            if line == ['\n']:
                break
            r.sub(r"[\n]", "", line[2])
            print(line)

load_room_graph()
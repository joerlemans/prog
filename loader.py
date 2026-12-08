from room import Room

def load_room_graph(filename):
    rooms = dict()
    with open("TinyAdv.dat") as f:
        while True:
            line = f.readline().split('\t')
            if line == ['\n']:
                break
            line[-1] = line[-1].removesuffix("\n")
            rooms.update({int(line[0]): Room(line[0], line[1], line[2])})
        
        while True:
            line = f.readline().split('\t')
            if line == ['\n']:
                break
            line[-1] = line[-1].removesuffix("\n")
            source_room = rooms[int(line[0])]
            line.pop(0)
            print(line)
            for i in range(0, len(line) - 1, 2):
                direction = line[i - 1]
                destination_room = int(line[i])
                source_room.add_connection(direction, rooms(destination_room))
    assert 1 in rooms
    assert rooms[1].s_description == "Outside building"
    assert rooms[1].has_connection("WEST")
    assert rooms[2].get_connection("EAST").s_description == "Outside building"


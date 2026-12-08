from room import Room

def load_room_graph(filename):
    rooms = dict()
    with open(filename) as f:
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
            for i in range(0, len(line) - 1, 2):
                direction = line[i]
                destination_room = int(line[i + 1])
                source_room.add_connection(direction, rooms[destination_room])
        return rooms[1]
    assert 1 in rooms
    assert rooms[1].s_description == "Outside building"
    assert rooms[1].has_connection("WEST")
    assert rooms[2].get_connection("EAST").s_description == "Outside building"

def load_synonyms(filename):
    with open(filename) as f:
        synonyms = dict()
        while True:
            line = f.readline().split('=')
            if line == ['\n']:
                break
            for i in range(0, len(line) - 1, 2):
                synonyms.update({line[i]: line[i + 1]})
        return synonyms

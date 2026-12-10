from room import Room
from items import Items

def load_room_graph(filename: str) -> 'Room':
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
                if "/" in line[i + 1]:
                    conditions = line[i + 1].split("/")
                    source_room.add_connection(line[i], rooms[int(conditions[0])], conditions[1])
                else:
                    source_room.add_connection(line[i], rooms[int(line[i + 1])], None)
        print(rooms[1].keys)
        print(rooms[1].cond_con)
        while True:
            line = f.readline().split("\t")
            if line == ['']:
                break
            line[-1] = line[-1].removesuffix("\n")
            rooms[int(line[2])].items.append(Items(line[0], line[1]))
                
    return rooms[1]
    assert 1 in rooms
    assert rooms[1].s_description == "Outside building"
    assert rooms[1].has_connection("WEST")
    assert rooms[2].get_connection("EAST").s_description == "Outside building"

def load_synonyms(filename: str) -> dict[str, str]:
    synonyms = dict()
    with open(filename) as f:
        while True:
            line = f.readline().split('=')
            if line == ['']:
                break
            line[-1] = line[-1].removesuffix("\n")
            for i in range(0, len(line) - 1, 2):
                synonyms.update({line[i]: line[i + 1]})
    return synonyms

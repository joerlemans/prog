import loader
import history

class Adventure():

    # Create rooms and items for the game that was specified at the command line
    def __init__(self, filename: str, syn_dat: str) -> None:
        self._current_room = loader.load_room_graph(filename)
        self.synonyms = loader.load_synonyms(syn_dat)
        self.history = history.History()
        self.items = list()
 
    # Pass along the description of the current room, be it short or long
    def room_description(self) -> str:
        return self._current_room.description()
    

    # Move to a different room by changing "current" room, if possible
    def move(self, direction: str) -> bool:
        has_key = False
        for i in self.items:
            for j in self._current_room.keys:
                if i.item == j[1] and direction == j[0]:
                    item = j[1]
                    has_key = True
        if has_key == False:
            item = None
        if self._current_room.get_connection(direction, item):
            connected = True
            self._current_room = self._current_room.get_connection(direction, item)
            if "FORCED" not in self._current_room.connections and "FORCED" not in adventure._current_room.cond_con:
                self.history._add_(self._current_room)
        else:
            connected = False
        return connected
    
    def back(self) -> None:
        self._current_room = self.history._back_()
        
    def _take_(self, item: str) -> bool:
        approved = False
        for i in self._current_room.items:
            if i.item == item:
                adventure.items.append(i)
                adventure._current_room.items.remove(i)
                approved = True
        return approved
    
    def _drop_(self, item: str) -> bool:
        approved = False
        for i in self.items:
            if i.item == item:
                adventure._current_room.items.append(i)
                adventure.items.remove(i)
                approved = True
        return approved
    
    
    def _help_(self) -> None:
        print(
            "You can move by typing directions such as EAST/WEST/IN/OUT\n"
            "QUIT quits the game.\n"
            "HELP prints instructions for the game.\n"
            "LOOK lists the complete description of the room and its contents.\n"
            "INVENTORY lists all items in your inventory."
                )
    
    def _inventory_(self) -> None:
        if self.items == []:
            print('Your inventory is empty.')
        else:
            for i in self.items:
                print(i)
if __name__ == "__main__":

    from sys import argv

    # Check command line arguments
    if len(argv) not in [1,2]:
        print("Usage: python3 adventure.py [name]")
        exit(1)

    # Load the requested game or else Tiny
    print("Loading...")
    if len(argv) == 2:
        game_name = argv[1]
    elif len(argv) == 1:
        game_name = "Small"
    filename = f"{game_name}Adv.dat"

    # Create game
    adventure = Adventure(filename, "Synonyms.dat")

    # Welcome user
    print("Welcome to Adventure.\n")

    # Print very first room description
    print(adventure.room_description())

    # Prompt the user for commands until they type QUIT
    adventure.history._add_(adventure._current_room)
    while True:

        adventure._current_room.set_visited()
        if adventure._current_room != adventure.history.stack[-1]:
            adventure.history._add_(adventure._current_room)
        command = input("> ").upper().split(" ")
        if command[0] in adventure.synonyms:
            command[0] = adventure.synonyms[command[0]]
        if command[0] == "QUIT":
            break
        elif command[0] == "TAKE":
            if adventure._take_(command[1]) == False:
                print('No such item.')
            else:
                print(f"{command[1]} taken.")
        elif command[0] == "DROP":
            if adventure._drop_(command[1]) == False:
                print('No such item.')
            else:
                print(f"{command[1]} dropped.")
        elif command[0] == "BACK":
            adventure.back()
            print(adventure.room_description())
            for i in adventure._current_room.items:
                print(i)
        elif command[0] == "LOOK":
            print(adventure._current_room.l_description)
            for i in adventure._current_room.items:
                print(i)
        elif command[0] == "HELP":
            print(
            "You can move by typing directions such as EAST/WEST/IN/OUT\n"
            "QUIT quits the game.\n"
            "HELP prints instructions for the game.\n"
            "LOOK lists the complete description of the room and its contents.\n"
            "INVENTORY lists all items in your inventory."
                )
        elif command[0] == "INVENTORY":
            adventure._inventory_()
        elif adventure.move(command[0]):
            print(adventure.room_description())
            for i in adventure._current_room.items:
                print(i)
        else:
            print('Invalid command')
        if "FORCED" in adventure._current_room.connections or "FORCED" in adventure._current_room.cond_con:
            adventure.move("FORCED")
            print(adventure.room_description())
            for i in adventure._current_room.items:
                print(i)
        
        
    
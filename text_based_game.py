# Kristenn Smith
# IT-140-m7-project-two-submission

# Game play instructions
def show_instructions():
    print("Welcome to The Cursed Garden Text Adventure Game")
    print("Collect 6 items to win the game, or be defeated by the Poison Ivy Queen")
    print("Move commands: go south, go north, go east, go west")
    print("Add item inventory: get 'item name'")

def player_status():
    print('**********************************')
    print('You are in the', current_room)
    print('Inventory:', inventory)
    if current_room != 'The Forgotten Greenhouse' and rooms[current_room]['item'] not in inventory:
        print('You see the', rooms[current_room]['item'] + '.')
        print('**********************************')

# Dictionary containing the rooms and inventory
rooms = {
    'The Forgotten Greenhouse': {'north': 'Rainbow Meadow', 'south': 'Healing Herb Sanctuary', 'east': 'Leaky Lab', 'west': 'Thorny Lair'},
    'Thorny Lair': {'east': 'The Forgotten Greenhouse', 'item': 'enchanted pruning shears'},
    'Healing Herb Sanctuary': {'east': 'Leaky Lab', 'north': 'The Forgotten Greenhouse', 'item': 'healing potion'},
    'Rainbow Meadow': {'east':'Fairy Fields', 'south': 'The Forgotten Greenhouse', 'item': 'moonflower seed'},
    'Fairy Fields': {'west': 'Rainbow Meadow', 'item': 'fairydust fertilizer'},
    'Whispering Fountain': {'south': 'Botanists Library', 'item': 'golden watering can'},
    'Botanists Library': {'north': 'Whispering Fountain', 'west': 'Forgotten Greenhouse', 'item': 'ancient watering can' },
    'Leaky Lab': {'west': 'Healing Herb Sanctuary', 'item': 'Poison Ivy Queen'},
    'exit': {},
}

# move commands and items 
directions = {'north', 'south', 'east', 'west'}
items = ['enchanted pruning shears', 'healing potion', 'moonflower seed', 'fairydust fertilizer', 'golden watering can','ancient watering can', 'villain']

# inventory is empty until player adds items
inventory = []

# start the player in the Forgotten Greenhouse
current_room = 'The Forgotten Greenhouse'

# show the player the game instructions
show_instructions()


# main game loop
while True:
    player_status()
    move_command = input('Enter your move: ').split()
    if move_command[0] == 'go':
        if len(move_command) != 2:
            print('Invalid move!')
        elif move_command[1] in rooms[current_room]:
            current_room = rooms[current_room][move_command[1]]
            if current_room == 'Leaky Lab':
                print("WOMP WOMP! You were captured by the Poison Ivy Queen. GAME OVER!")
                break
            elif move_command[1] not in directions:
                print('Invalid command!')
            elif move_command[1] not in rooms[current_room]:
                print("You can't go that way!")
            else:
                print('Invalid move!')
        elif move_command[0] == 'get':
            if len(move_command) == 1:
                print('Invalid move!')
            elif move_command[1] in rooms[current_room]['item'] and rooms[current_room]['item'] not in inventory:
                inventory.append(rooms[current_room]['item'])
                print(rooms[current_room]['item'], 'received!')
                if len(inventory) == 6:
                    print('You found all the items needed to defeat the evil Queen! You win! Thanks for playing!')
                    break
            elif move_command[1] not in rooms[current_room]['item']:
                if move_command[1] in items:
                    print("Can't get", move_command[1] + '!')
                else:
                    print('Invalid move!')
            else:
                print('Invalid move!')
        else:
            print('Invalid move!')

from characters import Players, selected_player

items = {
'swords':[
    {
    'name': 'Shortsword',
    'price': 100,
    'desc': 'Short enough for tight spaces and easy to carry, though it lacks reach against larger foes.'
    },
    {
    'name': 'Iron Broadsword',
    'price': 200,
    'desc': 'Weightier and deadlier than a shortsword, rewarding strong swings with brutal stopping power.'
    },
],
'potions':[
    {
    'name': 'Lesser Health Potion',
    'price': 30,
    'desc': 'Tastes bitter and barely numbs the pain, but it will stop light bleeding long enough to keep fighting.'
    },
    {
    'name': 'Intermediate Health Potion',
    'price': 50,
    'desc': 'Warm to the touch and glowing faintly, this potent brew knits torn flesh back together mid-battle.'
    }
]}

def shop(items):
    print('SHOP')
    print('1.) Swords \n2.) Potions')
    choice = int(input('What are you buying? (1-2) '))
    match choice:
        case 1:
            print('SWORDS')
            for i, swords in enumerate(items['swords'], start= 1):
                print(f'{i}.) {swords['name']:<30} {swords['desc']:<110} {swords['price']}')
            select = int(input('What type of swords? (1-2) '))
            if select - 1 >= len(items['swords']) or select - 1 < 0:
                print('not from our shop bozo')
            else:
                selected_item = items['swords'][select - 1]
                buy(selected_player, selected_item)
        case 2:
            print('POTIONS')
            for i, potions in enumerate(items['potions'], start= 1):
                print(f'{i}.) {potions['name']:<30} {potions['desc']:<110} {potions['price']}')
            select = int(input('What type of potions? (1-2) '))
            if select - 1 >= len(items['potions']) or select - 1 < 0:    
                print('not from our shop bozo')
            else:
                selected_item = items['potions'][select - 1]
                buy(selected_player, selected_item)

def buy(selected_player, item):
    if selected_player['gold'] < item['price']:
        print('Not enough gold teehee')
    else: 
        selected_player['gold'] -= item['price']
        selected_player['inventory'].append(item['name'])
        print(f'You bought a/an {item['name']}')
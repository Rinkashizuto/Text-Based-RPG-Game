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
    'heal': 25,
    'desc': 'Tastes bitter and barely numbs the pain, but it will stop light bleeding long enough to keep fighting.'
    },
    {
    'name': 'Intermediate Health Potion',
    'price': 50,
    'heal': 50,
    'desc': 'Warm to the touch and glowing faintly, this potent brew knits torn flesh back together mid-battle.'
    }
]}

def shop(items):
    print('SHOP')
    print('SWORDS')
    for i, swords in enumerate(items['swords'], start= 1):
        print(f'{i}.) {swords['name']:<30} {swords['desc']:<110} {swords['price']}')
    print('POTIONS')
    for i, potions in enumerate(items['potion'], start= 1):
        print(f'{i}.) {potions['name']:<30} {potions['desc']:<110} {potions['price']}')


def buy_item(player, item):
    if player.gold < item["price"]:
        print("You do not have enough gold.")
        return False

    player.gold -= item["price"]
    player.inventory.append(item.copy())
    print(f"Purchased {item['name']}. Gold: {player.gold}")
    return True

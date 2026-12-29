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
'potion':[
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
    print('SWORDS')
    for i, swords in enumerate(items['swords'], start= 1):
        print(f'{i}.) {swords['name']:<30} {swords['desc']:<110} {swords['price']}')
    print('POTIONS')
    for i, potions in enumerate(items['potion'], start= 1):
        print(f'{i}.) {potions['name']:<30} {potions['desc']:<110} {potions['price']}')


shop(items)

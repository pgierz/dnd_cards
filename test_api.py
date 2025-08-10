import requests

# Test the D&D API
try:
    r = requests.get('https://www.dnd5eapi.co/api/2014/spells/fireball')
    print(f'Status: {r.status_code}')
    if r.status_code == 200:
        data = r.json()
        print(f'Spell Name: {data.get("name", "Not found")}')
        print(f'Level: {data.get("level", "Unknown")}')
        print(f'School: {data.get("school", {}).get("name", "Unknown")}')
        print('✅ Spell API working!')
    else:
        print('❌ Spell API failed')
except Exception as e:
    print(f'❌ Error: {e}')

# Test monster API
try:
    r = requests.get('https://www.dnd5eapi.co/api/2014/monsters/goblin')
    print(f'\nMonster Status: {r.status_code}')
    if r.status_code == 200:
        data = r.json()
        print(f'Monster Name: {data.get("name", "Not found")}')
        print(f'Type: {data.get("type", "Unknown")}')
        print(f'CR: {data.get("challenge_rating", "Unknown")}')
        print('✅ Monster API working!')
    else:
        print('❌ Monster API failed')
except Exception as e:
    print(f'❌ Error: {e}')
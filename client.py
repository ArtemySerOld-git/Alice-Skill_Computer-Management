import argparse
import asyncio
import json
import os
import websockets
import webbrowser


argsparser = argparse.ArgumentParser()

argsparser.add_argument('--room', help='Current room')

args = argsparser.parse_args()

SERVER_URL = 'wss://alice.interstellar-group.ru/ws'

async def main():
    async with websockets.connect(SERVER_URL) as ws:
        print('Connected to server')

        await ws.send(json.dumps({'cmd': 0, 'room': args.room}).encode())

        try:
            while True:
                msg = await ws.recv()
                data = json.loads(msg)
                print(data)

                if data['cmd'] == 'open_browser':
                    webbrowser.open('https://ya.ru')
                elif data['cmd'] == 'open_film':
                    film_name = data['film_name']
                    match data['platform']:
                        case 'okko': webbrowser.open(f'https://okko.tv/search/{'%20'.join(film_name)}')
                        case 'rutube': webbrowser.open(f'https://rutube.ru/search/?query={'+'.join(film_name)}')
                        case 'youtube': webbrowser.open(f'https://www.youtube.com/results?search_query=фильм+{'+'.join(film_name)}')
                        case 'vk': webbrowser.open(f'https://vkvideo.ru/?q={'%20'.join(film_name)}')
                        case _: webbrowser.open(f'https://ya.ru/search/?text=фильм+{'+'.join(film_name)}')
                elif data['cmd'] == 'open_app':
                    os.system(f'"{data['app_name']}"')
        finally:
            print('Closing connection')
            await ws.send(json.dumps({'cmd': -1, 'room': args.room}).encode())
            exit(1)


asyncio.run(main())

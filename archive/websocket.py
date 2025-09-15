# %%
#!/usr/bin/env python

import asyncio
import websockets

from selenium import webdriver

driver = webdriver.Edge(r"./edgedriver_win64/msedgedriver.exe")
driver.get('https://wxw.moe')
if driver.current_url.startswith('https://wxw.moe/about'):
    driver.find_element('xpath','//*[@id="login_user_email"]').clear()
    driver.find_element('xpath','//*[@id="login_user_password"]').clear()
    # driver.find_element('xpath','//*[@id="login_user_email"]').send_keys("admin@hana-sweet.top")
    driver.find_element('xpath','//*[@id="login_user_email"]').send_keys("luminovoez@gmail.com")
    driver.find_element('xpath','//*[@id="login_user_password"]').send_keys("Kalmia777")
    # s = driver.find_element('xpath','//*[@id="login_new_user"]')
    # print(s)
    # print(s.tag_name)
    # s.submit()
    driver.find_element('xpath','//*[@id="login_new_user"]').submit()

driver.get('https://wxw.moe/web/public')


async def process(message):
    print(message)

async def public():    
    extra_headers = {
        'Sec-WebSocket-Extensions': 'permessage-deflate; client_max_window_bits',
        'Sec-WebSocket-Key': 'ifI/sslUXQTu22uc1m1GrA==',
        'Sec-WebSocket-Protocol': '-0S2_fmvT3FakbmsVBrf_ZECESu9GV1TZ8OuZEvqKro',
        'Sec-WebSocket-Version': '13',
    }
    # async for websocket in websockets.connect('wss://wss.wxw.moe/api/v1/streaming/?', extra_headers=extra_headers):
    async for websocket in websockets.connect('wss://wss.wxw.moe/api/v1/streaming/?'):
        try:
            await websocket.send(b'{"type":"subscribe","stream":"public"}')
            async for message in websocket:
                await process(message)
        except websockets.ConnectionClosed:
            continue

async def user():
    extra_headers = {
        'Sec-WebSocket-Extensions': 'permessage-deflate; client_max_window_bits',
        'Sec-WebSocket-Key': 'ifI/sslUXQTu22uc1m1GrA==',
        'Sec-WebSocket-Protocol': '-0S2_fmvT3FakbmsVBrf_ZECESu9GV1TZ8OuZEvqKro',
        'Sec-WebSocket-Version': '13',
    }
    async for websocket in websockets.connect('wss://wss.wxw.moe/api/v1/streaming/?', extra_headers=extra_headers):
        try:
            await websocket.send(b'{"type":"subscribe","stream":"user"}')
            async for message in websocket:
                await process(message)
        except websockets.ConnectionClosed:
            continue

print('ever')
asyncio.run(public())
asyncio.run(user())
print('never')




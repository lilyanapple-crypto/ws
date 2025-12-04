# 单人回显版（入门）
# chat/consumers.py
import json
from channels.generic.websocket import AsyncWebsocketConsumer

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()
        await self.send(text_data=json.dumps({'message': '连接成功！'}))

    async def receive(self, text_data=None, bytes_data=None):
        await self.send(text_data=json.dumps({'message': f'你发送了: {text_data}'}))
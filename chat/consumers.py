import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .models import Message
from django.contrib.auth import get_user_model

User = get_user_model()

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_id = self.scope['url_route']['kwargs']['room_id']
        self.group_name = f'chat_{self.room_id}'
        self.user = self.scope.get('user')
        if not self.user or not self.user.is_authenticated:
            await self.close()
            return
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()
        await self.channel_layer.group_send(self.group_name, {
            'type': 'system_message',
            'message': f'{self.user.username} joined the room',
            'user': self.user.username,
        })

    async def disconnect(self, close_code):
        if hasattr(self, 'group_name'):
            await self.channel_layer.group_send(self.group_name, {
                'type': 'system_message',
                'message': f'{self.user.username} left the room',
                'user': self.user.username,
            })
            await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        msg_type = data.get('type', 'message')
        if msg_type == 'typing':
            await self.channel_layer.group_send(self.group_name, {
                'type': 'typing_indicator',
                'user': self.user.username,
                'is_typing': data.get('is_typing', False),
            })
        elif msg_type == 'message':
            content = data.get('message', '').strip()
            if not content:
                return
            msg = await self.save_message(content)
            await self.channel_layer.group_send(self.group_name, {
                'type': 'chat_message',
                'message': content,
                'user': self.user.username,
                'user_id': self.user.id,
                'timestamp': msg.timestamp.isoformat(),
                'msg_id': msg.id,
            })

    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            'type': 'message',
            'message': event['message'],
            'user': event['user'],
            'user_id': event['user_id'],
            'timestamp': event['timestamp'],
            'msg_id': event['msg_id'],
        }))

    async def typing_indicator(self, event):
        if event['user'] != self.user.username:
            await self.send(text_data=json.dumps({
                'type': 'typing',
                'user': event['user'],
                'is_typing': event['is_typing'],
            }))

    async def system_message(self, event):
        await self.send(text_data=json.dumps({
            'type': 'system',
            'message': event['message'],
        }))

    @database_sync_to_async
    def save_message(self, content):
        return Message.objects.create(
            sender=self.user, room_id=self.room_id, content=content
        )

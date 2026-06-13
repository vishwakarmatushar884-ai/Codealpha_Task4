import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .models import WhiteboardAction

class WhiteboardConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_id = self.scope['url_route']['kwargs']['room_id']
        self.group_name = f'whiteboard_{self.room_id}'
        self.user = self.scope.get('user')
        if not self.user or not self.user.is_authenticated:
            await self.close()
            return
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()
        history = await self.get_history()
        await self.send(text_data=json.dumps({'type': 'history', 'actions': history}))

    async def disconnect(self, close_code):
        if hasattr(self, 'group_name'):
            await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        action_type = data.get('type')
        if action_type == 'draw':
            await self.save_action(data)
            await self.channel_layer.group_send(self.group_name, {
                'type': 'whiteboard_action',
                'action': data,
                'user': self.user.username,
            })
        elif action_type == 'clear':
            await self.clear_history()
            await self.channel_layer.group_send(self.group_name, {
                'type': 'whiteboard_clear',
                'user': self.user.username,
            })

    async def whiteboard_action(self, event):
        await self.send(text_data=json.dumps({
            'type': 'draw',
            'action': event['action'],
            'user': event['user'],
        }))

    async def whiteboard_clear(self, event):
        await self.send(text_data=json.dumps({'type': 'clear'}))

    @database_sync_to_async
    def get_history(self):
        actions = WhiteboardAction.objects.filter(room_id=self.room_id).order_by('timestamp')
        return [a.action_data for a in actions]

    @database_sync_to_async
    def save_action(self, data):
        WhiteboardAction.objects.create(
            room_id=self.room_id, user=self.user, action_data=data
        )

    @database_sync_to_async
    def clear_history(self):
        WhiteboardAction.objects.filter(room_id=self.room_id).delete()

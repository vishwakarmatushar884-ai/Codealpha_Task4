import json
from channels.generic.websocket import AsyncWebsocketConsumer

class MeetingConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_id = self.scope['url_route']['kwargs']['room_id']
        self.group_name = f'meeting_{self.room_id}'
        self.user = self.scope.get('user')
        if not self.user or not self.user.is_authenticated:
            await self.close()
            return
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()
        await self.channel_layer.group_send(self.group_name, {
            'type': 'peer_joined',
            'user_id': str(self.user.id),
            'username': self.user.username,
        })

    async def disconnect(self, close_code):
        if hasattr(self, 'group_name'):
            await self.channel_layer.group_send(self.group_name, {
                'type': 'peer_left',
                'user_id': str(self.user.id),
                'username': self.user.username,
            })
            await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        msg_type = data.get('type')
        data['from_user'] = str(self.user.id)
        if msg_type in ['offer', 'answer', 'ice-candidate', 'screen-share-start', 'screen-share-stop']:
            await self.channel_layer.group_send(self.group_name, {
                'type': 'webrtc_signal',
                'data': data,
                'sender_channel': self.channel_name,
            })

    async def webrtc_signal(self, event):
        if event.get('sender_channel') != self.channel_name:
            await self.send(text_data=json.dumps(event['data']))

    async def peer_joined(self, event):
        await self.send(text_data=json.dumps({
            'type': 'peer-joined',
            'user_id': event['user_id'],
            'username': event['username'],
        }))

    async def peer_left(self, event):
        await self.send(text_data=json.dumps({
            'type': 'peer-left',
            'user_id': event['user_id'],
            'username': event['username'],
        }))

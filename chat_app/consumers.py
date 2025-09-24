import json
from channels.generic.websocket import AsyncWebsocketConsumer
from .models import chat,Group
from channels.db import database_sync_to_async

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
       

        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = f'chat_{self.room_name}'

        await self.channel_layer.group_add(
                self.room_group_name,
                self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        
        text_data_json = json.loads(text_data)
        message = text_data_json['message']

        group = await self.get_group(self.room_group_name)   #study 
        chat_obj=chat(
            content=message,
            group=group,
            user=self.scope["user"]

        )
        await database_sync_to_async(chat_obj.save)()

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message,
                'username': self.scope["user"].username,
            }
        )

    async def chat_message(self, event):
        message = event['message']
        username= event['username']

        await self.send(text_data=json.dumps({
            'message': message,
            'username': username
        }))


   #''' @database_sync_to_async
    #def get_group(self, group_name):
      #  return Group.objects.get(name=group_name)'''
    @database_sync_to_async
    def get_group(self, group_name):
        group, created = Group.objects.get_or_create(name=group_name)
        return group    
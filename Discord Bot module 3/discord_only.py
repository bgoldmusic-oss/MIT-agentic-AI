from dotenv import load_dotenv
import discord
import os

# Load environment variable form .env file
load_dotenv()

# Set up intents
intents = discord.Intents.default()
intents.message_content = True # ensure that your bot can read message content

# Create the client <-- ADD IT HERE
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print('We have logged in as {0.user}'.format(client))


@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send('Hello!')

client.run(os.getenv('TOKEN'))

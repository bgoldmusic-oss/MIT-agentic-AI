from dotenv import load_dotenv
from openai import OpenAI # OpenAI Library
import discord
import os 

# set openai api key
load_dotenv()
OPENAI_KEY = os.getenv('OPENAI_KEY')
oa_client = OpenAI(api_key=OPENAI_KEY)

# ask openai to repond like a welsh poet in welsh
def call_openai(question):
    # call the openai API
    completion = oa_client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": f"RRespond to the following question first in Welsh like a poet from the mabinogion, then provide an English translation. Format it as:\n\nCymraeg:\n[Welsh response]\n\nEnglish:\n[English translation]\n\nQuestion: {question}",
            }
        ]
    )
    # Print the reponse
    reponse = completion.choices[0].message.content
    print(reponse)
    return reponse

# Set up intents
intents = discord.Intents.default()
intents.message_content = True # Ensure bot can read messages
client = discord.Client(intents=intents)

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('$hello'):
        await message.channel.send('Hello!')
    if message.content.startswith('$question'):
        print(f"Message: {message.content}")
        message_content = message.content.split("$question") [1]
        print(f"Question: {message.content}")
        reponse = call_openai(message_content)
        print(f"Assistant: {reponse}")
        await message.channel.send(reponse)


client.run(os.getenv('TOKEN'))

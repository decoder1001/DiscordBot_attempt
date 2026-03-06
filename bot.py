import os 
import discord
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv # dotenv used for working 
                               # with .env files
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("GUILD_ID")

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

try: # Converts GUILD_ID into a discord object for commands
    GUILD = discord.Object(id=int(GUILD_ID))
except ValueError:
    print("Error: GUILD_ID in .env is not a vaild number!")
    exit(1)

class Client(commands.Bot):
    async def on_ready(self): # Readys the bot, I.E. bot is online
        print(f'Logged in as {self.user}')

        try:
            guild = self.get_guild(int(GUILD_ID))
            synced = await self.tree.sync(guild=guild)
            print(f'Synced {len(synced)} commands to guild {guild.id}')

        except Exception as e:
            print(f"Error syncing commands: {e}")

    async def on_message(self, message):
        if message.author == self.user:
            return
        
        if message.content.startswith('hello'):
            await message.channel.send(f'Hi there {message.author}')

    async def on_reaction_add(self, reaction, user):
        await reaction.message.channel.send('You reacted')

client = Client(command_prefix="!", intents=intents) # Command prefix legacy due to discord

@client.tree.command(name="hello", description="Say hello!", guild=GUILD)
async def sayHello(interaction: discord.Interaction):
    await interaction.response.send_message("Hi there!")

@client.tree.command(name="printer", description="Print whatever you type", guild=GUILD)
async def Printer(interaction: discord.Interaction, printer: str):
    await interaction.response.send_message(printer)

@client.tree.command(name="embed", description="Embed demo", guild=GUILD)
async def embed(interaction: discord.Interaction):
    embed = discord.Embed(title="Testing embed", url="https://youtube.com", description="Description", color=discord.Color.red())
    embed.add_field(name="Field 1 Title", value="Sub field test 1", inline=False)
    embed.add_field(name="Field 2 Title", value="Sub field test 2", inline=False)
    embed.set_footer(text="This is a footer")
    embed.set_author(name=interaction.user.name)
    await interaction.response.send_message(embed=embed)

@client.tree.command(name="connect", description="Connect to a voice channel", guild=GUILD)
async def join(interaction: discord.Interaction):
    
client.run(TOKEN)

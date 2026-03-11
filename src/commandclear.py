import discord
from discord import app_commands
from discord.ext import commands
import config
from discord.ui import View, Select

TOKEN=config.TOKEN

intents=discord.Intents.default()
intents.members=True
intents.message_content=True
bot=commands.Bot(command_prefix="cmd!",intents=intents)

@bot.event
async def on_ready():
    print(f"LogIn {bot.user.name}")
    bot.tree.clear_commands(guild=None)
    await bot.tree.sync(guild=None)
    game=discord.Game("Ver0.1")
    await bot.change_presence(status=discord.Status.idle,activity=game)
    print("Ready")


bot.run(TOKEN)
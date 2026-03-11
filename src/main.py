import discord
from discord import app_commands
from discord.ext import commands
import config

INITIAL_EXTENSIONS=config.Cogs

intents=discord.Intents.default()
intents.members=True
intents.message_content=True
bot=commands.Bot(command_prefix="cmd!",intents=intents)

@bot.event
async def on_ready():
    print(f"LogIn {bot.user.name}")
    # bot.tree.clear_commands(guild=discord.Object(id=config.Guild_id))
    for cog in INITIAL_EXTENSIONS:
        await bot.load_extension(cog)
        print(cog)
    await bot.tree.sync(guild=discord.Object(id=config.Guild_id))
    game=discord.Game("Ver0.1")
    await bot.change_presence(status=discord.Status.idle,activity=game)
    print("Ready")

@bot.tree.command(name="reload",description="Cogのリロード")
@app_commands.guilds(config.Guild_id)
async def reload(inter:discord.Interaction):
    try:
        for cog in INITIAL_EXTENSIONS:
            await bot.reload_extension(cog)
        await bot.tree.sync(guild=discord.Object(id=config.Guild_id))
        await inter.response.send_message("リロードしました",ephemeral=True)
    except Exception as e:
        await inter.response.send_message(f"Error\n{e}")
    

bot.run(config.TOKEN)
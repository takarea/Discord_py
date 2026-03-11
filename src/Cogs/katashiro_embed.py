import discord
from discord import app_commands
from discord.ext import commands
import config

class k_embed(commands.Cog):
    def __init__(self,bot:commands.Bot):
        self.bot=bot

    @app_commands.command(name="katashiro_embed",description="カタシロ共有用embed")
    @app_commands.guilds(config.Guild_id)
    async def ktem(self,inter:discord.Interaction,datetime:str,plat_form:str,pl:str,kp:str,subkp:str):
        embed=discord.Embed(title="カタシロ",color=discord.Colour.green())
        embed.add_field(name="日時",value=datetime,inline=False)
        embed.add_field(name="プラットフォーム",value=f"`{plat_form}`",inline=False)
        embed.add_field(name="プレイヤー",value=f"`{pl}`",inline=False)
        embed.add_field(name="キーパー",value=f"`{kp}`",inline=False)
        embed.add_field(name="サブキーパー",value=f"`{subkp}`",inline=False)

        await inter.response.send_message(embed=embed)


async def setup(bot:commands.Bot):
    await bot.add_cog(k_embed(bot))
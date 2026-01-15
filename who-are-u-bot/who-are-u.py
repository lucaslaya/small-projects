import os
from dotenv import load_dotenv
import discord

from discord.ext import commands

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='who', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command(name='areu')
async def _are_u(ctx):
    count = 0

    async for member in ctx.guild.fetch_members():
        if not member.bot and (member.nick != None) and not member.guild_permissions.administrator and (member.nick.find('|') == -1):
        #if member.nick != None:
            try:
                print(f'{member.name} has nickname {member.nick}: Renaming too {member.nick} | {member.name}')
                new_nick = f'{member.nick} | {member.name}'
                if len(new_nick) > 32:
                    new_nick = new_nick[:28] + '...'

                await member.edit(nick=new_nick, reason='Bunch of idiots in this server')
                count += 1
            except:
                await ctx.send(f'{member.name} has a paragraph for a nickname: {member.nick}')

    if count > 0:
        await ctx.send(f'Renamed {count} users')

bot.run(TOKEN)

import os
from helpers import *
from collections import deque
import asyncio

from dotenv import load_dotenv
import discord
from discord.ext import commands

# Bot setup and initialization
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

song_queue = deque()

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command(name='stop')
async def _stop(ctx):
    if ctx.voice_client is None:
        return await ctx.send('Not active already.')

    if ctx.voice_client.is_playing() or ctx.voice_client.is_paused():
        ctx.voice_client.stop()

    song_queue.clear()

    voice_channel = ctx.voice_client.channel

    await ctx.voice_client.disconnect()
    await ctx.send(f'Stopped playing and disconnected from {voice_channel}')

@bot.command(name='pause')
async def _pause(ctx):
    if ctx.voice_client is None:
        return await ctx.send('Not in a voice channel')

    if not ctx.voice_client.is_playing():
        return await ctx.send('Already paused')

    ctx.voice_client.pause()
    await ctx.send(f'Paused playback')

@bot.command(name='resume')
async def _resume(ctx):
    if ctx.voice_client is None:
        return await ctx.send('Not in a voice channel')

    if not ctx.voice_client.is_paused():
        return await ctx.send('Already playing')

    ctx.voice_client.resume()
    await ctx.send(f'Resumed playing')

@bot.command(name='skip')
async def _skip(ctx):
    if ctx.voice_client and (ctx.voice_client.is_paused() or ctx.voice_client.is_playing()):
        await ctx.send('Skipping current song')
        ctx.voice_client.stop()
    else:
        await ctx.send('Nothing to skip')

@bot.command(name='play')
async def _play(ctx, *args):
    if len(args) == 0:
        return await ctx.send('Please enter a song name or url')

    voice_channel = ctx.author.voice.channel

    if ctx.author.voice is None:
        return await ctx.send('Join a voice channel to listen to music')

    if ctx.voice_client is None:
        await voice_channel.connect()
    elif ctx.voice_client != voice_channel:
        await ctx.voice_client.move_to(voice_channel)

    audio_query = ' '.join(args)

    yt_dl = get_vid(audio_query)
    songs = yt_dl.get('entries', [])

    if songs == []:
        return await ctx.send(f'{audio_query} - No results found')

    song = songs[0]
    song_title = song['title']
    song_url = song['url']

    song_queue.append((song_title, song_url))

    if ctx.voice_client.is_paused() or ctx.voice_client.is_playing():
        await ctx.send(f'Added to queue: {song_title}')
    else:
        #await ctx.send(f'Now playing: {song_title}')
        await play_next(ctx, ctx.voice_client)

async def play_next(ctx, voice_client):
    global song_queue
    if len(song_queue) != 0:
        title, audio_url = song_queue.popleft()

        def after(error):
            asyncio.run_coroutine_threadsafe(play_next(ctx, voice_client), bot.loop)

        audio_source = discord.FFmpegOpusAudio(audio_url)
        voice_client.play(audio_source, after=after)

        await ctx.send(f'Now playing: {title}')

    else:
        await ctx.send('Finished playing. Disconnecting...')
        await voice_client.disconnect()

bot.run(TOKEN)

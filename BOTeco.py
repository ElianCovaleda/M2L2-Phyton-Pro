
import discord
from discord.ext import commands
import random

description = '''Bot que clasifica basura
module.

There are a number of utility commands being showcased here.'''

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='?', description=description, intents=intents)

basuras = [
    ("cascara de fruta", "orgánico"),
    ("botella", "inorgánico"),
    ("carton", "orgánico"),
    ("plastico", "inorgánico")
]

dicBasuras = dict(basuras)


@bot.event
async def on_ready():
    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('------')

@bot.command()
async def comandos(ctx):
    """Lista los comandos soportados"""
    await ctx.send("?quees [basura]")
    await ctx.send("?queconoces")

@bot.command()
async def quees(ctx, *, basura: str):
    """Clasifica basura"""
    es = dicBasuras.get(basura, "no se que es")
    await ctx.send(es)

@bot.command()
async def queconoces(ctx):
    """Lista la basura que sabe clasificar"""
    for clave, valor in basuras:
        await ctx.send(f"{clave} es {valor}")
    await ctx.send("...solo eso por ahora")

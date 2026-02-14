import discord
from discord.ext import commands
import random
from discord.ext.commands import bot
import json
import requests
from keep_alive import keep_alive

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='%', intents=intents)

def get_quote():
    response = requests.get('https://zenquotes.io/api/random')
    json_data = json.loads(response.text)
    quote = json_data[0] ['q'] + " - " + json_data[0]['a']
    return quote


@bot.event
async def on_ready():
    print(f"**Logged in as {bot.user}**")

@bot.command()
async def hello(ctx):
    await ctx.send(f"**Yo Wsg {ctx.author.name}!**")

@bot.command()
async def whoami(ctx):
    await ctx.send(f"**You Are {ctx.author.name}!**")

@bot.command()
async def mcbuildidea(ctx):
    ideas = [
        "A Creeper-Proof Underground Bunker",
        "A Huge Castle On a Hill",
        "An Underwater Glass Base",
        "A Volcano Survival Base",
        "A Space Station In The Sky",
        "A Giant Treehouse Village",
        "A Futuristic Museum",
        "A Snow Kingdom In A Frozen Biome",
        "A Secret Redstone Vault",
        "A Skyscraper That Goes To Max Height",
        "A Redstone Trap"
    ]

    idea = random.choice(ideas)
    await ctx.send(f"**You Should Build {idea}**")

@bot.command()
async def randomnum(ctx):
    await ctx.send(random.randint(1, 10))

@bot.command()
async def creeper(ctx):
    await ctx.send("**BOOM!** https://tenor.com/view/creeper-creeper-explosion-creeper-exploding-minecraft-explosion-gif-1998175499377859627")

@bot.command()
async def mckool(ctx):
    await ctx.send("** # Minecraft is the Awesomest Game Ever! **")

@bot.command()
async def randomquote(ctx):
    quote = get_quote()
    await ctx.send(quote)


keep_alive()

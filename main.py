import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bulderbot está online como {bot.user}!")

@bot.command()
async def helpme(ctx):
    await ctx.send(
        "Olá! Eu sou o Bulderbot. 🤖\n"
        "Estou aqui para ajudar na moderação do servidor!"
    )

bot.run(os.getenv("DISCORD_TOKEN"))

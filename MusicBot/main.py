import discord
from discord.ext import commands

from config import TOKEN
from logic import quiz


intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)
players = {}
letters = ["A", "B", "C", "D"]


@bot.event
async def on_ready():
    print("Music quiz bot is ready")


async def send_question(ctx):
    player = players[ctx.author.id]
    question = player["quiz"][player["number"]]
    text = f"Question {player['number'] + 1}/{len(quiz)}\n{question['text']}\n"

    for index, answer in enumerate(question["answers"]):
        text += f"{letters[index]}. {answer}\n"

    text += "Reply with !answer A, B, C, or D"
    await ctx.send(text)


@bot.command()
async def start(ctx):
    players[ctx.author.id] = {
        "quiz": quiz,
        "number": 0,
        "score": 0,
    }
    await ctx.send("Quiz started!")
    await send_question(ctx)


@bot.command()
async def answer(ctx, letter=None):
    if ctx.author.id not in players:
        await ctx.send("Type !start first.")
        return

    if letter is None:
        await ctx.send("Type !answer A, !answer B, !answer C, or !answer D.")
        return

    letter = letter.upper()
    if letter not in letters:
        await ctx.send("Please choose A, B, C, or D.")
        return

    player = players[ctx.author.id]
    question = player["quiz"][player["number"]]
    chosen_answer = question["answers"][letters.index(letter)]

    if chosen_answer == question["correct"]:
        player["score"] += 1
        await ctx.send("Correct!")
    else:
        await ctx.send(f"Wrong! The answer was {question['correct']}.")

    player["number"] += 1

    if player["number"] == len(quiz):
        await ctx.send(
            f"Quiz finished! Your score is {player['score']}/{len(quiz)}."
        )
        return

    await send_question(ctx)


@bot.command()
async def hint(ctx):
    if ctx.author.id not in players:
        await ctx.send("Type !start first.")
        return

    player = players[ctx.author.id]
    if player["number"] == len(quiz):
        await ctx.send("The quiz is finished.")
        return

    await ctx.send(player["quiz"][player["number"]]["hint"])


@bot.command()
async def score(ctx):
    if ctx.author.id not in players:
        await ctx.send("Type !start first.")
        return

    player = players[ctx.author.id]
    await ctx.send(f"Your score is {player['score']}/{player['number']}.")


@bot.command()
async def restart(ctx):
    await ctx.invoke(bot.get_command("start"))


@bot.command()
async def info(ctx):
    await ctx.send(
        "!start - begin\n"
        "!answer A - answer A\n"
        "!hint - get a hint\n"
        "!score - see your score\n"
        "!restart - start again"
    )


bot.run(TOKEN)

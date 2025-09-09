import discord
import json
import os
from dotenv import load_dotenv

# 載入環境變數
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# 載入 JSON 關鍵字設定
with open("replies.json", "r", encoding="utf-8") as f:
    keyword_responses = json.load(f)

# intents 要打開 message_content 才能讀取訊息文字
intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"已登入：{client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:  # 避免機器人回覆自己
        return

    if isinstance(message.channel, discord.DMChannel):  
        return  # 不處理私訊，只回應公開頻道

    content = message.content.lower()
    for keyword, reply in keyword_responses.items():
        if keyword in content:
            await message.channel.send(reply)
            break  # 找到第一個就停

client.run(TOKEN)

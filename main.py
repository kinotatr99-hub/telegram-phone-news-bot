import telebot
import feedparser
import schedule
import time
import os

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")

bot = telebot.TeleBot(TOKEN)

RSS_FEEDS = [
    "https://www.samsung.com/ru/feed/",
    "https://www.macrumors.com/macrumors.xml",
    "https://www.ixbt.com/export/news.rss"
]

KEYWORDS = ["samsung", "galaxy", "iphone", "ios", "apple"]
posted_links = set()

def fetch_news():
    posts = []

    for feed_url in RSS_FEEDS:
        feed = feedparser.parse(feed_url)

        for entry in feed.entries[:5]:
            title = entry.title.lower()
            link = entry.link

            if any(k in title for k in KEYWORDS):
                if link not in posted_links:
                    posts.append((entry.title, link))
                    posted_links.add(link)

    return posts[:3]

def post_news():
    news = fetch_news()
    if not news:
        return

    text = "📱 Новинки смартфонов (Samsung / iPhone)\n\n"

    for title, link in news:
        text += f"🔹 {title}\n{link}\n\n"

    bot.send_message(CHANNEL_ID, text)

schedule.every(4).hours.do(post_news)

while True:
    schedule.run_pending()
    time.sleep(60)

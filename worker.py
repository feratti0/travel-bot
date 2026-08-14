from js import fetch, Response
import json


async def on_fetch(request, env):
    if request.method != "POST":
        return Response.new("Bot is alive!")

    data = await request.json()

    message = data.get("message", {})
    chat = message.get("chat", {})
    text = message.get("text", "")

    chat_id = chat.get("id")

    if not chat_id:
        return Response.new("OK")

    if text == "/start":
        answer = (
            "Привет! 👋\n\n"
            "Я твой туристический бот 🗺️\n\n"
            "Скоро я смогу подобрать тебе "
            "интересные места и составить готовый маршрут."
        )
    else:
        answer = (
            "Я получила твоё сообщение 😊\n\n"
            "Скоро я научусь подбирать места "
            "и строить маршруты."
        )

    token = env.BOT_TOKEN

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    body = json.dumps({
        "chat_id": chat_id,
        "text": answer
    })

    await fetch(
        url,
        method="POST",
        headers={
            "Content-Type": "application/json"
        },
        body=body
    )

    return Response.new("OK")

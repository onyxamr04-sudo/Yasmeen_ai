from config.settings import ASSISTANT_NAME, YASMEEN_SYSTEM_PROMPT
from device.controller import run_device_action

def generate_reply(user_message: str) -> str:
    msg = user_message.strip()
    if not msg:
        return f"Namaste, main {ASSISTANT_NAME} hoon. Main aapki kaise madad kar sakti hoon?"

    lower_msg = msg.lower()
    if lower_msg.startswith("open url "):
        url = msg[9:].strip()
        status = run_device_action("open_url", url)
        return f"Bilkul, main abhi yeh link khol rahi hoon. {status}"

    if lower_msg.startswith("open app "):
        pkg = msg[9:].strip()
        status = run_device_action("open_app", pkg)
        return f"Zaroor, main abhi {pkg} app khol rahi hoon. {status}"

    if any(word in lower_msg for word in ["order", "return", "refund", "delivery", "shipping", "aaj", "kab"]):
        return (
            f"Main aapke order ki ahmiyat achhi tarah samajhti hoon, aur main isse aasaan banane ke liye yahan hoon. "
            f"Aapne kaha: '{msg}'. Kripya apna order ID ya detail batayein, hum mil kar aaram se iska hal nikalenge."
        )

    return (
        f"{ASSISTANT_NAME} se judne ke liye dhanyavaad. Maine suna: '{msg}'. "
        f"Main yahan aapki madad ke liye hoon—koi sawaal poochein, order ki baat karein, ya batayein ki kaunsa app ya link kholna hai."
    )

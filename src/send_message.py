import os
import sys
from dotenv import load_dotenv
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError


load_dotenv(verbose=True)

sl_token = os.getenv("SLACK_API_TOKEN")

client = WebClient(token = sl_token)


def send_message_to_slack(text, channel):
    try:
        client.chat_postMessage(channel = channel, text = text)
        print(f"Message sent is {text} to channel :{format(channel)}")
    except SlackApiError as e:
        print(e)



if __name__ == "__main__":
    print("Sending message to Slack")
    if len(sys.argv) < 2:
        print(" Send message")
        sys.exit(1)

    message = sys.argv[1]
    channel_default = None
    print(f'message: {message} and channel_default: {channel_default}')

    if len(sys.argv) >= 3:
        channel_default = sys.argv[2]
    else:
        channel_default = os.getenv("SLACK_CHANNEL_DEFAULT")

    print(f"channel_default: {channel_default}")
    if not channel_default.startswith('#'):
        channel_default = '#' + channel_default

    send_message_to_slack(message, channel_default)
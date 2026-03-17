import os
import requests

def send(webhook, message):
    if webhook:
        requests.post(webhook, json={"content": message})
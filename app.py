from flask import Flask, render_template, url_for, jsonify
import requests
import json
import threading
import time
import datetime
app = Flask(__name__)
hourStarts = ["00:00:00","01:00:00","02:00:00","03:00:00","04:00:00","05:00:00","06:00:00","07:00:00","08:00:00","09:00:00","10:00:00","11:00:00","12:00:00","13:00:00","14:00:00","15:00:00","16:00:00","17:00:00","18:00:00","19:00:00","20:00:00","21:00:00","22:00:00","23:00:00"
]
def get_meme():
    try:
        link = 'https://meme-api.com/gimme/Omori'
        request = requests.get(link)
        if request.status_code == 200:
            file = request.json()
            title = file["title"]
            image = file["url"]
            nsfw = file["nsfw"]
            author = file["author"]
        return {"title": title, "image": image, "nsfw" : nsfw, "author": author}
    except:
        return {"title": "Error: Data Won't Load", "image": "", "nsfw" : "", "author": ""}

newmeme = get_meme()

@app.route('/')
def index():
    return render_template('index.html', title=newmeme["title"], image=newmeme["image"], author=newmeme["author"])

@app.route('/meme')
def memestat():
    return jsonify(newmeme)

def fetch():
    global newmeme
    newmeme = get_meme()

def background_task():
    while True:
        if datetime.datetime.now().strftime("%H:%M:%S") in hourStarts:
            fetch()
        time.sleep(1)

my_thread = threading.Thread(target=background_task)
my_thread.daemon = True
my_thread.start()

if __name__ == "__main__":
    app.run(debug=False)
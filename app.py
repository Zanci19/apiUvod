from flask import Flask, render_template_string
import requests

app = Flask(__name__)

CAT_API_URL = "https://cataas.com/cat"

@app.route('/')
def index():
    response = requests.get(CAT_API_URL)
    if response.status_code == 200: cat_image_url = response.url
    else: cat_image_url = None

    html = '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>mačkon dneva</title>
    </head>
    <body style="text-align:center;">
        <h1>Mačkon dneva!!11!</h1>
        {% if cat_image_url %}
            <img src="{{ cat_image_url }}" alt="muc" style="max-width: 90%; border: 5px solid black;"/>
        {% else %}
            <p>sori, ni mačkona 😭</p>
        {% endif %}
        <p>osveži stran za novega mačkona 😊</p>
    </body>
    </html>
    '''

    return render_template_string(html, cat_image_url=cat_image_url)

if __name__ == "__main__":
    app.run(debug=True)

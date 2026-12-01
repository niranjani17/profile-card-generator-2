from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    name = request.form['name']
    bio = request.form['bio']
    image = request.form['image']
    color = request.form.get('color', '#6C63FF')
    return render_template('card.html', name=name, bio=bio, image=image, color=color)

if __name__ == '__main__':
    app.run(debug=True)

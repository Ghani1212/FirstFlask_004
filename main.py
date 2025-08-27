from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        name = request.form.get('name')
        if name:
            result = f"Hello, {name}!"
        else:
            result = "Please enter a name."
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
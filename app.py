from flask import Flask, request, render_template

app = Flask(__name__)
@app.route('/')
def tt():
  return render_template("index.html")
app.run()
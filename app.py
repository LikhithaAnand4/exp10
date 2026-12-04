from flask import Flask
app=Flack(__name__)
@app.route("/")
def home():
  return "Hello student python docker container executed successfully"

if __name__=="__main__":
  app.run(host="0.0.0.0",port=5000)

from flask import Flask, jsonify, request

app = Flask(__name__)

# Add this to handle the base URL
@app.route('/', methods=['GET'])
def index():
    return jsonify({"status": "App is running", "message": "Go to /hello for the data"})

@app.route('/hello', methods=['GET'])
def helloworld():
    data = {"data": "Hello World"}
    return jsonify(data)

if __name__ == '__main__':
    # host 0.0.0.0 is essential for Docker
    app.run(host='0.0.0.0', port=9001)

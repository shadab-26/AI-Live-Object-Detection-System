from flask import Flask, render_template, Response, request, jsonify
from detect import generate_frames, set_search

app = Flask(__name__)


# Home Page
@app.route("/")
def index():
    return render_template("index.html")


# Live Video Feed
@app.route("/video_feed")
def video_feed():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


# Set Search Term (called when user clicks Search button)
@app.route("/set_search", methods=["POST"])
def set_search_route():
    term = request.json.get("search", "")
    set_search(term)
    return jsonify({"status": "ok", "search": term})


# Status API
@app.route("/status")
def status():
    return jsonify({
        "status": "Running",
        "model": "YOLOv8",
        "camera": "Android IP Webcam"
    })


# Run Flask
if __name__ == "__main__":
    print("=" * 50)
    print(" AI Live Object Detection Server Starting...")
    print(" Open Browser: http://127.0.0.1:5000")
    print("=" * 50)

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True,
        threaded=True,
        use_reloader=False
    )
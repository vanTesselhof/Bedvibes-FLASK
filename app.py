from flask import Flask, render_template, request, jsonify, url_for

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/album_art")
def album_art():
    # In a real application, you would have logic here to get the album art from a Bluetooth device.
    # For now, we'll just return a placeholder.
    return jsonify(
        {"album_art_url": url_for("static", filename="alsa-scarlett-gui.png")}
    )


@app.route("/play", methods=["POST"])
def play():
    print("Playback started")
    return ("", 204)


@app.route("/pause", methods=["POST"])
def pause():
    print("Playback paused")
    return ("", 204)


@app.route("/stop", methods=["POST"])
def stop():
    print("Playback stopped")
    return ("", 204)


@app.route("/volume", methods=["POST"])
def set_volume():
    volume = request.form.get("volume")
    print(f"Volume set to {volume}")
    return ("", 204)


@app.route("/set_equalizer", methods=["POST"])
def set_equalizer():
    settings = request.form.get("settings")
    print(f"Equalizer settings: {settings}")
    return ("", 204)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

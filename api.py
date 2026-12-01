from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/likes", methods=["GET"])
def likes():
    uid = request.args.get("uid")
    region = request.args.get("region")

    if not uid or not region:
        return jsonify({
            "error": "UID aur region zaroori hain"
        }), 400

    return jsonify({
        "status": "success",
        "uid": uid,
        "region": region.upper(),
        "message": "Request received"
    })

if __name__ == "__main__":
    app.run()

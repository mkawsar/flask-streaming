from flask import jsonify


def success(data=None, message="ok", status=200):
    body = {"message": message}
    if data is not None:
        body["data"] = data
    return jsonify(body), status


def error(message, status=400):
    return jsonify({"error": message}), status

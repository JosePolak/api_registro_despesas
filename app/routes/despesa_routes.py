from flask import Blueprint, jsonify

despesa_bp = Blueprint("despesas", __name__, url_prefix="/despesas")


@despesa_bp.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200

from flask import Blueprint, jsonify

main_bp = Blueprint('main_bp', __name__)

@main_bp.route('/', methods=['GET'])
def boas_vindas():
    return jsonify({"message": "Boas-vindas ao InvestTrack"})
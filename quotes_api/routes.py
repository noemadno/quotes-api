import random

from flask import Blueprint, jsonify

from .data import quotes


bp = Blueprint("quotes", __name__, url_prefix="/api/quotes")


def quote_not_found():
    return jsonify({"error": "نقل‌قولی یافت نشد"}), 404


@bp.route("/", methods=["GET"])
def get_quotes():
    return jsonify(quotes)


@bp.route("/<int:quote_id>", methods=["GET"])
def get_quote(quote_id):
    quote = next(
        (quote for quote in quotes if quote["id"] == quote_id),
        None
    )

    if quote is None:
        return quote_not_found()

    return jsonify(quote)


@bp.route("/random", methods=["GET"])
def get_random_quote():
    if not quotes:
        return quote_not_found()

    return jsonify(random.choice(quotes))


@bp.route("/categories", methods=["GET"])
def get_categories():
    categories = sorted({
        quote["category"] for quote in quotes
    })

    return jsonify(categories)
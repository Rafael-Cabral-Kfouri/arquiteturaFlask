from flask import abort, jsonify
from flask_restful import Resource

from pydaria.ext.database import db
from pydaria.models import Product


class ProductResource(Resource):
    def get(self):
        products = db.session.execute(db.select(Product)).scalars().all()
        if not products:
            abort(204)
        return jsonify({"products": [product.to_dict() for product in products]})


class ProductItemResource(Resource):
    def get(self, product_id):
        product = db.session.execute(
            db.select(Product).where(Product.id == product_id)
        ).scalar_one_or_none()
        if product is None:
            abort(404)
        return jsonify(product.to_dict())

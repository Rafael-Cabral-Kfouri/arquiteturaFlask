from flask import abort, render_template

from pydaria.ext.database import db
from pydaria.models import Product


def index():
    products = db.session.execute(db.select(Product)).scalars().all()
    return render_template("index.html", products=products)


def product(product_id):
    product = db.session.execute(
        db.select(Product).where(Product.id == product_id)
    ).scalar_one_or_none()
    if product is None:
        abort(404, "produto nao encontrado")
    return render_template("product.html", product=product)

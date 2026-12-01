from flask import Flask, abort, render_template

app = Flask(__name__)

SERVICES = {
    "tent": {
        "name": "Палатка 3-местная",
        "price": 600,
        "duration": "3 места, двухслойная",
        "description": "Лёгкая трёхместная туристическая палатка с тамбуром и водостойким тентом 4000 мм.",
    },
    "sleeping_bag": {
        "name": "Спальный мешок",
        "price": 300,
        "duration": "Комфорт до -5 °C",
        "description": "Тёплый кокон-спальник с компрессионным мешком для весенне-осенних походов.",
    },
    "backpack": {
        "name": "Рюкзак 70 л",
        "price": 400,
        "duration": "Анатомическая спинка",
        "description": "Вместительный треккинговый рюкзак с поясным ремнём и накидкой от дождя.",
    },
}


@app.get("/")
def menu():
    return render_template("menu.html", services=SERVICES)


@app.get("/services/<slug>")
def service_detail(slug):
    service = SERVICES.get(slug)
    if service is None:
        abort(404)
    return render_template("drink.html", service=service)


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404
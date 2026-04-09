from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///recipe.db"
db = SQLAlchemy(app)

class Recipe(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    time = db.Column(db.String(50))
    serves = db.Column(db.String(50))
    rating = db.Column(db.Float, default=0)
    total_ratings = db.Column(db.Integer, default=0)

class Ingredient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    recipe_id = db.Column(db.Integer, db.ForeignKey('recipe.id'))
    item = db.Column(db.String(100))

class Step(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    recipe_id = db.Column(db.Integer, db.ForeignKey('recipe.id'))
    instruction = db.Column(db.String(200))

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    recipes = Recipe.query.all()
    return render_template("index.html", recipes=recipes)

@app.route("/recipe/<int:id>")
def recipe(id):
    recipe = Recipe.query.get(id)
    ingredients = Ingredient.query.filter_by(recipe_id=id).all()
    steps = Step.query.filter_by(recipe_id=id).all()
    return render_template("recipe.html", recipe=recipe, ingredients=ingredients, steps=steps)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form.get("name")
        time = request.form.get("time")
        serves = request.form.get("serves")
        ingredients = request.form.get("ingredients").split(",")
        steps = request.form.get("steps").split(",")

        recipe = Recipe(name=name, time=time, serves=serves)
        db.session.add(recipe)
        db.session.flush()

        for item in ingredients:
            db.session.add(Ingredient(recipe_id=recipe.id, item=item.strip()))
        for instruction in steps:
            db.session.add(Step(recipe_id=recipe.id, instruction=instruction.strip()))

        db.session.commit()
        return redirect("/")
    return render_template("add.html")

@app.route("/rate/<int:id>", methods=["POST"])
def rate(id):
    recipe = Recipe.query.get(id)
    new_rating = int(request.form.get("rating"))
    recipe.total_ratings += 1
    recipe.rating = ((recipe.rating * (recipe.total_ratings - 1)) + new_rating) / recipe.total_ratings
    db.session.commit()
    return redirect(f"/recipe/{id}")

if __name__ == "__main__":
    app.run(debug=True)
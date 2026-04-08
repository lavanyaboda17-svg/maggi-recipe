from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///recipe.db"
db = SQLAlchemy(app)

class Recipe(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    time = db.Column(db.String(50))
    serves = db.Column(db.String(50))

class Ingredient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    item = db.Column(db.String(100))

class Step(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    instruction = db.Column(db.String(200))

with app.app_context():
    db.create_all()
    if Recipe.query.first() is None:
        db.session.add(Recipe(name="Maggi Noodles", time="5 Minutes", serves="1 Person"))
        for item in ["1 packet Maggi noodles", "1.5 cups water", "1 Maggi masala packet", "1 tsp butter", "Vegetables (optional)"]:
            db.session.add(Ingredient(item=item))
        for instruction in ["Boil 1.5 cups of water in a pan", "Add butter and vegetables", "Add Maggi noodles and masala", "Cook for 2 minutes stirring occasionally", "Turn off flame and serve hot!"]:
            db.session.add(Step(instruction=instruction))
        db.session.commit()
        print("✅ Data inserted!")

@app.route("/")
def home():
    recipe = Recipe.query.first()
    ingredients = Ingredient.query.all()
    steps = Step.query.all()
    return render_template("index.html", recipe=recipe, ingredients=ingredients, steps=steps)

if __name__ == "__main__":
    app.run(debug=True)
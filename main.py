import app
from flask import Flask, render_template, redirect, request # will need redirect and request for the post and get from the webpage
from flask_scss import Scss
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import time


# Setup the app
app = Flask(__name__) # name of our object
Scss(app)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db" # we'll name the database... database
db = SQLAlchemy(app)

app.jinja_env.globals['time'] = time
class MyTask(db.Model): # This tells SQLAlchemy: “Define a table in the database called my_task (by default, lowercased class name).”
   # Each db.Column(...) → Defines a column in that table, with its type and constraints:
    id = db.Column(db.Integer, primary_key=True) #  id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(100), nullable=False)
    completed = db.Column(db.Boolean)
    created = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    #updated_at = db.Column(db.DateTime, nullable=False)
    def __repr__(self) -> str: # this allows me to print the object, but instead of printing the address in memory i can print a nickname (It comes from “representation,” so the short form makes sense)
        return f"Task {self.id}"


    def __init__(self, content, completed):
        self.content = content
        self.completed = completed



 #in order to create a route to our home page I need to use the flask decorator and create a route
@app.route("/", methods = ["POST", "GET"]) # this will be the homepage, that can add tasks (post) and retrieve them (get)
def index():
    # Add a task
    if request.method == "POST": #if i'm trying to send data...
        current_task = request.form["content"] # ...then i need to gather content (from the index.html page)
        new_task = MyTask(current_task, True)
        # now that we have a new task we need to send it off to the database
        try:
            db.session.add(new_task)
            db.session.commit() # sends it to database
            return redirect("/") #return back to the homepage
        except Exception as e:
            print(f"ERROR: {e}")
            return f"ERROR:{e}"
    # See all current tasks
    else:
        tasks = MyTask.query.order_by(MyTask.created).all() # can order the tasks by the date. newest on top
        return render_template("index.html", tasks = tasks) # This is our home page and I need to decorate this

# Now let's program the logic for our "delete" button on the web app.
@app.route("/delete/<int:id>")
def delete_task(id:int):
    task = MyTask.query.get_or_404(id) # remember everything has unique primary key, so we will edit/delete based on that ("id").
    try:
        db.session.delete(task)
        db.session.commit() # once we've deleted our task we want to commit our session
        return redirect("/")
    except Exception as e:
        return f"ERROR:{e}"

# Now let's edit an item.
@app.route("/edit/<int:id>", methods = ["POST", "GET"]) # remember, this route must also match the route in our html form (index.html)
def edit(id:int):
    task = MyTask.query.get_or_404(id)
    if request.method == "POST": # we need to check if we are trying to send new info, or get info.
        task.content = request.form["content"] # if it's a post, then we update the contents and tap into the property "content"
        try:
            db.session.commit() # bc we already have this in our DB we just need to log in and commit that
            return redirect("/") # redirect to the homepage
        except Exception as e:
            return f"ERROR:{e}"
    else: #once we edit it we need to refresh the page
        return render_template("edit.html", task = task)




if __name__ == "__main__":
    with app.app_context(): # need to create a context manager here
        db.create_all()
    app.run(debug=True) # want debug to stay on so Flask is always updating itself

"""
It looks like you are using part x for the first time, which appears to be a CPU/GPU etc. Cpu like this require xyz, did
check that these dependencies were met?
Also have attribute (built/tested in real life, proven). binary yes or no. can we trust it or not.

The templates folder will hold every individual web page of our website
the static folder will hold our CSS or javascript files




for Ship Date of a BOM, change the name to "date last shipped"


"""
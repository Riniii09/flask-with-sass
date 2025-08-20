from flask import Flask, render_template, redirect, request
from flask_sqlalchemy import SQLAlchemy
from flask_scss import Scss
from datetime import datetime

app = Flask(__name__)
Scss(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todolist.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(250), nullable=False)
    complete = db.Column(db.Integer, default=0)
    created = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"Task {self.id}"
    
with app.app_context():
    db.create_all()

@app.route('/', methods=['POST', 'GET'])
def index():
    # Adding a new task
    if request.method == "POST":
        current_task = request.form['content']
        if not current_task:
            return redirect('/')
        new_task = Task(content=current_task)
        try:
            db.session.add(new_task)
            db.session.commit()
            return redirect('/')
        except Exception as e:
            print(f"ERROR: {e}")
            return f"ERROR: {e}"
    # Show all tasks
    else:
        tasks = Task.query.order_by(Task.created).all()
        return render_template('index.html', tasks=tasks)
    
#https://www.home.com/delete
@app.route('/delete/<int:id>')
def delete(id: int):
    delete_task = Task.query.get_or_404(id)
    try:
        db.session.delete(delete_task)
        db.session.commit()
        return redirect('/')
    except Exception as e: 
        print(f"ERROR: {e}")
        return f"ERROR: {e}"
    
@app.route('/edit/<int:id>', methods=["POST", "GET"])
def edit(id: int):
    edit_task = Task.query.get_or_404(id)
    if request.method == "POST":
        edit_task.content = request.form['content']
        try:
            db.session.commit()
            return redirect('/')
        except Exception as e:
            print(f"ERROR: {e}")
            return f"ERROR: {e}"
    else:
        return render_template('edit.html', task=edit_task)
        

@app.route('/testing')
def testing():
    return render_template('testing.html')

if __name__ == "__main__":
    app.run(debug=True)
    

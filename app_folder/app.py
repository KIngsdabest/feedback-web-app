# this is server script
# flask is a python framework that develops lightweight server for web app
# flask_sqlalchemy allows the server to communicate with the database
from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
# initialise the server by creating a Flask instance
# we refer to the server as app
app = Flask(__name__)
ENV = 'PROD'
if ENV == 'DEV':
    app.debug = True
    # connect to the local postgresql database in our laptop
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:King3636@localhost/feedback_live_local'
elif ENV == 'PROD':
    #connect to a remote cloud database
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://web_uzb8_user:3kjUwDmjCtd3oHu3meEjvmGzLFKrZuvF@dpg-d9d13ot8nd3s73cdk88g-a.singapore-postgres.render.com/web_uzb8'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# create a database adaptor
dbAdaptor = SQLAlchemy(app)

# define a database model (define the structure in which we store data)
class FeedbackForm(dbAdaptor.Model):
    __tablename__ = 'feedback_live_local_table'
    # define a table that has 5 columns
    # by setting primary_key to True, it makes each id unique
    id = dbAdaptor.Column(dbAdaptor.Integer, primary_key=True)
    name = dbAdaptor.Column(dbAdaptor.String(50), unique=True)
    area = dbAdaptor.Column(dbAdaptor.String(50))
    rating = dbAdaptor.Column(dbAdaptor.Integer)
    comments = dbAdaptor.Column(dbAdaptor.Text())
    # define the constructor function that builds the table
    def __init__(self, name, area, rating, comments):
        self.name = name
        self.area = area
        self.rating = rating
        self.comments = comments


# routing (define how do we navigate the web app)
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    if request.method == 'POST':
        name = request.form['NAME']
        area = request.form['AREA']
        rating = request.form['rating']
        comment = request.form['COMMENT']
        if name == '' or area == '':
            return render_template('index.html', message='Please fill up all mandatory fields')
        
        # if the form is fully filled
        # first check if the name DOESN'T already exist in the database
        if dbAdaptor.session.query(FeedbackForm).filter(name == FeedbackForm.name).count() == 0:
            # create a new table row and upload all the data
            row = FeedbackForm(name, area, rating, comment)
            dbAdaptor.session.add(row)
            dbAdaptor.session.commit()
            return render_template('success.html')
        else:
            return render_template('fail.html')

        return render_template('index.html')
    



if __name__ == '__main__':
    app.run()




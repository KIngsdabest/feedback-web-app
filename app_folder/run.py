from app import app, dbAdaptor
app.app_context().push()
dbAdaptor.create_all()
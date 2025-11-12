# final model.py

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, date, time, timedelta
#app=Flask(__name__)
#app.config['SECRET_KEY']= ''
#app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///Exp.db'

#from app import app
#creating db object
db = SQLAlchemy()
class Admin(db.Model):
    __tablename__='Admin'
    
    Name=db.Column(db.String, primary_key=True)
    Password=db.Column(db.Integer)


class Doctor(db.Model):

    __tablename__ = 'doctortable'

    id = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String(50), nullable=False)
    Password = db.Column(db.String(50), nullable=False, unique=True)
    Experience = db.Column(db.Integer, nullable=False)
    Department = db.Column(db.String(50), nullable=False)
    Specialisation = db.Column(db.String(50), nullable=True)
    meetings = db.relationship('Meeting', backref='doctor', cascade='all, delete-orphan' ,lazy=True)
    slots = db.relationship('Schedule', backref='doctor', cascade='all,delete-orphan', lazy=True)
    


class Patient(db.Model):
    __tablename__ = 'patienttable'
    id = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String(50), nullable=False)
    Password = db.Column(db.String(50), nullable=False, unique=True)
    Department = db.Column(db.String(50), nullable=True)
    appointments = db.relationship('Meeting', backref='patient', cascade='all, delete-orphan' ,lazy=True)
    test = db.relationship('Test', backref='patient', lazy=True)



class Meeting(db.Model):
    # one time # one doctor with one-->patient # different combo
    __tablename__ = 'meetingtable'

    meet_id= db.Column(db.Integer, primary_key=True)
    Date=db.Column(db.String, db.ForeignKey('Schedule.Date'))
    Time=db.Column(db.String, db.ForeignKey('Schedule.Time'))
    doctor_id= db.Column(db.Integer, db.ForeignKey(
        'doctortable.id'), nullable=True)
    patient_id= db.Column(db.Integer, db.ForeignKey(
        'patienttable.id'),nullable=True)

    status=db.Column(db.String(50), default="Imcomplete")
class Test(db.Model):
    __tablename__ = 'testtable'

    id = db.Column(db.Integer, primary_key=True)
    
    patient_id=db.Column(db.Integer, db.ForeignKey(
        'patienttable.id'), unique=True, nullable=False)
    
    Diagonisis=db.Column(db.String(2000), nullable=True)
    Lab=db.Column(db.String(2000), nullable=True)
    Medicine=db.Column(db.String(2000), nullable=True)
class Schedule(db.Model):
    __tablename__='Schedule'
    id=db.Column(db.Integer, primary_key=True)
    doctor_id= db.Column(db.Integer, db.ForeignKey(
        'doctortable.id'), nullable=False, unique=False)
    
    Date=db.Column(db.String, nullable=False)
    Time=db.Column(db.String, nullable=False)
    Status=db.Column(db.String,default="Open")


#checking model dummy  data!
#if __name__ == "__main__":
 #  with app.app_context():
  #      db.drop_all()
   #     db.create_all()
    #    doc1= Doctor(Name="DOC1", Password="1234",
     #                 Experience=10, Department="Child", Specialisation="MD")
     #   doc2= Doctor(Name="Doc2", Password="5678", Experience=8, Department="Medicine")
#
      #  db.session.add(doc1)
        
       # db.session.commit()
   #     print("Dummy data added successfully!")
        #var = doctor = Doctor.query.all()
        #for d in var:
         #  print(d.id, d.Name)
        #add initial Patient
        #add initial Patient
        #patient1= Patient(Name="Patient1", Password="220")
     #   #patient2= Patient(Name="Farhein Altzer", Password="halfol_90", Department="Dermatology")
        #db.session.add(patient1)
       # db.session.add(patient2)
        #db.session.commit()
        
	 #declare admin
        #db.session.add(Admin(Name="ADMIN", Password="1"))
        #db.session.commit()
     #   Meeting.query.filter_by(Date_Time=datetime(year=2025, month=11, day=1, hour=11, minute=30)).delete() 
        #db.session.commit()
        #db.session.add(Meeting(Date_Time=datetime(year=2025, month=11, day=1, hour=11, minute=30),doctor_id= 1,patient_id= 1))
        #db.session.commit()
        #print('done')
 #       var = meet = Meeting.query.all()
        #for d in var:
         #   print(d.meet_id, d.patient_id,d.Date_Time)
        
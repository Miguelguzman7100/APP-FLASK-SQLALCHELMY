from db import db


class Mascota(db.Model):

    #Nombre de tabla 
    __tablename__="mascota"



    #conjunto de atributos
    #Llave primaria 
    id=db.Column(db.Integer, primary_key=True)
    nombre=db.Column(db.String(50))
    dueño=db.Column(db.String(50))
    contacto=db.Column(db.String(15))



    #metodo constructor para mapear datos a los campos definidos


    def __init__(self, nombre, dueño, contacto):

        self.nombre=nombre
        self.dueño=dueño
        self.contacto=contacto
        
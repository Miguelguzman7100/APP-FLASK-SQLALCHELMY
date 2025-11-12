from flask import Flask, render_template, request, redirect, url_for
from db import db
from Mascotas import Mascota




class Programa:
 
    def __init__(self):
      
        self.app=Flask(__name__)
        self.app.config['SQLALCHEMY_DATABASE_URI']="sqlite:///mascotas.sqlite3"

        #agregar la db a nuestra aplicacion
        db.init_app(self.app)

        self.app.add_url_rule('/', view_func=self.buscarTodos)
        self.app.add_url_rule('/nuevo', view_func=self.agregar, methods=["GET","POST"])

        #iniciar servidor

        with self.app.app_context():
            db.create_all()
        self.app.run(debug=True)


    def buscarTodos(self):


        return render_template('mostrarTodos.html',mascotass=Mascota.query.all())




    def agregar(self):

        #Verificar si debe enviar el formulario o procesar los datos

        if request.method=="POST":

            #crear un objeto de la clase Mascota con lo valores del formulario 
            nombre=request.form['nombre']
            dueño=request.form['dueño']
            contacto=request.form['contacto']

            miMascota=Mascota(nombre,dueño,contacto)

            #guardar el objeto en la db
            db.session.add(miMascota)
            db.session.commit()


            return redirect(url_for('buscarTodos'))
        
        return render_template('Nuevomascotas.html')
    
miPrograma=Programa()
    
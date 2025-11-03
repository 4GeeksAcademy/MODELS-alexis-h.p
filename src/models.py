from typing import List
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, Column, Table, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

db = SQLAlchemy()

favorites_table = Table(
    "favorites",
    db.Model.metadata,
    Column("user_id", ForeignKey("user.id")),
    Column("character_id", ForeignKey("character.id")),


)

class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(15), unique=True, nullable=False)
    firstname: Mapped[str] = mapped_column(String(70),nullable=False)
    lastname: Mapped[str] = mapped_column(String(70), nullable=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)

    favorites: Mapped[List["Character"]] = relationship(
        "Character",
        secondary=favorites_table,
        back_populates="favorites_by"
        )

    inventario: Mapped[List["Objetos"]] = relationship(back_populates="dueño")
  

    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            "username": self.username,
            "firstname": self.firstname,
            "lastname": self.lastname,
            "favorites": [character.serialize() for character in self.favorites],
            "inventario": [objetos.serialize() for objetos in self.inventario]
            # do not serialize the password, its a security breach
        }


class Character(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30),nullable=False)
    descripcion: Mapped[str] = mapped_column(String(500),nullable=False)
    img: Mapped[str] = mapped_column(String(255),nullable=False)

    favorite_by: Mapped[List["User"]] = relationship (
        "User",
        secondary=favorites_table,
        back_populates="favorites_by"

    )

    grimorio_de_hechizos: Mapped[List["Poderes"]] = relationship(back_populates="dueño")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "descripcion": self.descripcion,
            "img": self.img,
            "grimorio_de_hechizos": [hechizos.serialize() for hechizos in self.grimorio_de_hechizos]
        }

class Poderes(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    character_id: Mapped[int] = mapped_column(ForeignKey("character.id"))
    name: Mapped[str] = mapped_column(String(30),nullable=False)
    efecto: Mapped[str] = mapped_column(String(100),nullable=False)
    coste: Mapped[int] = mapped_column(nullable=False)
    daño: Mapped[int] = mapped_column(nullable=False)
    descripcion: Mapped[str] = mapped_column(String(100),nullable=False)

    dueño: Mapped["Character"] = relationship(back_populates="grimorio_de_hechizos")


    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "efecto": self.efecto,
            "coste": self.coste,
            "daño": self.daño,
            "descripcion": self.descripcion
         }
            
class Objetos(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    name: Mapped[str] = mapped_column(String(30),nullable=False)
    efecto: Mapped[str] = mapped_column(String(100),nullable=False)
    coste: Mapped[int] = mapped_column(nullable=False)
    descripcion: Mapped[str] = mapped_column(String(100),nullable=False)

    dueño: Mapped["User"] = relationship(back_populates="inventario")


    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "efecto": self.efecto,
            "coste": self.coste,
            "descripcion": self.descripcion,
            "autor_id": self.user_id
            
         }
            

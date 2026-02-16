types = [
  'Grass','Ice','Poison','Rock','Fire',
  'Dragon','Dark','Electric','Ground','Water',
  'Fairy','Fairy','Steel', 'Normal','Ghost',
  'Bug', 'Fighting','Psychic'

]

from pokemon.models import Type
from pokemon.extensions import db
def create_pokemon_types():
  for type in types:
    pt = Type(name=type)
    db.session.add(pt)
    db.session.commit()

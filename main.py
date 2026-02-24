from fastapi import FastAPI
from pydantic import BaseModel
import json

app = FastAPI()

with open("pokemons.json", "r", encoding="utf-8") as f:
    pokemons = json.load(f)

class Pokemon(BaseModel):
    id: int
    name: str    

@app.get("/total_pokemons")
def get_total_pokemons():
    return {"total": len(pokemons)}


@app.post("/pokemons")
def add_pokemon(pokemon: Pokemon):
    pokemons.append(pokemon.model_dump())
    with open("pokemons.json", "w", encoding="utf-8") as f:
        json.dump(pokemons, f)
    return pokemon 

@app.delete("/pokemons/{pokemon_id}")
def delete_pokemon(pokemon_id: int):
    for p in pokemons:
        if p["id"] == pokemon_id:
            pokemons.remove(p)
            with open("pokemons.json", "w", encoding="utf-8") as f:
                json.dump(pokemons, f, ensure_ascii=False, indent=2)
            return {"message": "Pokémon supprimé !"}
    return {"message": "Pokémon introuvable"}

@app.put("/pokemons/{pokemon_id}")
def update_pokemon(pokemon_id: int, updated: Pokemon):
    for i, p in enumerate(pokemons):
        if p["id"] == pokemon_id:
            pokemons[i] = updated.model_dump()
            with open("pokemons.json", "w", encoding="utf-8") as f:
                json.dump(pokemons, f, ensure_ascii=False, indent=2)
            return {"message": "Pokémon modifié !", "pokemon": updated}
    return {"message": "Pokémon introuvable"}

@app.get("/pokemons")
def get_pokemons():
    return pokemons

@app.get("/pokemons/{pokemon_id}")
def get_pokemon(pokemon_id: int):
    for p in pokemons:
        if p["id"] == pokemon_id:
            return p
    return {"message": "Pokémon introuvable"}
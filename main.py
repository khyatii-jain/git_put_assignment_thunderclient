from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI()

movies = [
 {
 "id": 1,
 "title": "3 Idiots",
 "director": "Rajkumar Hirani",
 "genre": "Comedy Drama",
 "language": "Hindi",
 "release_year": 2009
 },
 {
 "id": 2,
 "title": "Baahubali",
 "director": "S S Rajamouli",
 "genre": "Action Drama",
 "language": "Telugu",
 "release_year": 2015
 }
]
class MovieUpdate(BaseModel):
    title: str
    director:str
    genre:str
    language:str
    release_year:int
    
    
@app.get('/movies')
def get_movies():
    return movies

@app.put("/movies/{movie_id}")
def update_movies(movie_id:int, movie:MovieUpdate):
  for is_availablemovie in movies:
        if is_availablemovie["id"] == movie_id:
            is_availablemovie.update(movie.model_dump())
            return {
                "detail": "movie updated successfully",
                "movie": is_availablemovie
            }
  raise HTTPException(status_code=404, detail="Product not found")
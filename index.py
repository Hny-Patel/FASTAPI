from fastapi import FastAPI
from pydantic import BaseModel

# Initialize FastAPI application instance.
app = FastAPI()

# In-memory store of names; keys are integer IDs and values are names.
names = {1: "John", 2: "Jane", 3: "Bob"}


@app.get("/")
def test():
    """Root endpoint for health check."""
    # Return a simple JSON hello message.
    return {"message": "Hello World"}


names = {1: "John", 2: "Jane", 3: "Bob"}
# print(names[1])

@app.get("/names")
def get_names():
    """Return all names in the in-memory dictionary."""
    # This endpoint is read-only and returns the entire map.
    return names


@app.get("/names/{name_id}")
def names_search(name_id: int):
    """Fetch a single name by integer ID from the dict."""
    # Validate that the ID exists to avoid KeyError.
    if name_id not in names:
        # Optional: raise HTTPException(404, detail="Not Found") if you want proper 404.
        return {"error": "Not found", "id": name_id}
    return {"id": name_id, "name": names[name_id]}

@app.get("/add_name")
def add_names(id: int, name: str):
    """Add a new name via query parameters (not a RESTful best practice)."""
    # This is a demonstration of using GET to mutate state, usually should be POST.
    names[id] = name
    return {
        "id": id,
        "name": name,
        "message": "Name added successfully",
        "names": names,
    }


@app.post("/add_name_diff")
def add_name_diff():
    """Add a fixed sample name in request body-less POST."""
    # This always inserts a static key/value pair for example purposes.
    names['new_id'] = 'new_name'
    return {"message": "Name added successfully", "names": names}



class new_name(BaseModel):
    new_id: int
    new_name: str


@app.post("/add_name2")
def Add_new_name(Newdata: new_name):
    names[Newdata.new_id] = Newdata.new_name
    return {"message": "Name added successfully", "names": names}

# def add_detudet_new_value(newdata):    
#     students[newdata.stud_id] = newdata.name
#     return students
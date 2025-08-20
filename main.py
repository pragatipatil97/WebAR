###from fastapi import FastAPI
##from fastapi.middleware.cors import CORSMiddleware
#from pydantic import BaseModel

#app = FastAPI(title="Marker WebAR Backend", version="1.0.0")

# CORS: allow all for development; restrict in production
#app.add_middleware(
 ##  allow_origins=["*"],
 #  allow_credentials=True,
 #  allow_methods=["*"],
 #   allow_headers=["*"],
#)

#class VolumePayload(BaseModel):
 ##  breadth: float
 #   height: float
#  volume: float

#@app.get("/")
#def root():
#   return {"ok": True, "message": "Backend is running"}

#@app.post("/volume")
#def volume(p: VolumePayload):
    # TODO: store to DB, analytics, etc.
 #   print("Received:", p.dict())
  #  return {"received": p.dict()}

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Allow requests from any origin (for testing)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class CubeData(BaseModel):
    length: float
    breadth: float
    height: float
    volume: float

@app.get("/")
def root():
    return {"ok": True, "message": "Backend is running"}

@app.post("/volume")
def receive_volume(data: CubeData):
    print("Received from frontend:", data)
    return {"ok": True, "message": "Volume received"}

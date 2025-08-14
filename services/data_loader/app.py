import uvicorn
import fastapi
from dal import Dal

app = fastapi.FastAPI()
dal = Dal()
dal.create_table()

@app.get("/Load")
def load_data():
    return dal.get_agents().to_dict()

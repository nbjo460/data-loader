import uvicorn
import fastapi
from dal import Dal
# import dal

app = fastapi.FastAPI()

dal = Dal()

@app.get("/Load")
async def load_data():
    df = dal.get_agents()
    if df is not None:
        return df.to_dict(orient="records")
    return {"message": "No agents found"}

@app.get("/CreateTable")
async def load_data():
    return dal.create_table()
@app.get("/Add")
def add():
    return dal.add_agent()



if __name__ == "__main__":
    # זה מפעיל שרת API
    uvicorn.run(app, host="127.0.0.1", port=8000)
from fastapi import FastAPI, status
from fastapi.responses import JSONResponse
from uvicorn import run

app = FastAPI() 

@app.get("/api/health", summary="Health check endpoint")
async def health_check():
    return JSONResponse(status_code=status.HTTP_200_OK, content={"status": True, "message": "Service is healthy"})

if __name__ == "__main__":
    run(app, host="0.0.0.0", port=8000)
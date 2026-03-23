from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI(title="游戏多模态风险检测与信用评分系统")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "后端服务运行成功！三模态模型已加载"}

@app.get("/api/train")
def api_train():
    import train
    result = train.run_train()
    return result

@app.post("/api/predict")
def api_predict(user_data: dict):
    import predict
    score = predict.run_predict(user_data)
    return {"user_id": user_data.get("user_id"), "credit_score": score}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
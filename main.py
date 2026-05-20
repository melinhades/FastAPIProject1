from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import news, favorite, user, history
from utils.exception_handler import register_exception_handler

app = FastAPI()
# 注册异常处理器
register_exception_handler(app)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    return {"message": "Hello World"}


# 挂载路由/注册路由
app.include_router(news.router)
app.include_router(user.router)
app.include_router(favorite.router)
app.include_router(history.router)

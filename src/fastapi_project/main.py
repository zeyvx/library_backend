from fastapi import FastAPI, HTTPException, Response
import uvicorn
from authx import AuthX, AuthXConfig
from fastapi_project.config import SECRET_KEY
from fastapi_project.schemas import User

app = FastAPI()

config = AuthXConfig()
config.JWT_SECRET_KEY = SECRET_KEY
config.JWT_ACCESS_COOKIE_NAME = 'my_token'
config.JWT_TOKEN_LOCATION = ['cookies']
config.JWT_COOKIE_SECURE = False
config.JWT_COOKIE_CSRF_PROTECT = False

security = AuthX(config=config)

@app.post("/login")
def login(creds: User, response: Response):
    if creds.login == 'zeyvx' and creds.password == 'admin1234':
        token = security.create_access_token(uid='1')
        response.set_cookie(config.JWT_ACCESS_COOKIE_NAME, token)
        return {'access_token': token}
    else:
        raise HTTPException(status_code=401, detail='Incorrect login or password')


@app.get("/protected")
def protected():
    ...


if __name__ == '__main__':
    uvicorn.run("fastapi_project.main:app", reload=True)
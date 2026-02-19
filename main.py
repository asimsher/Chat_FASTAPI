from fastapi import FastAPI
import uvicorn
from mysite.api import auth, people, group, user, chat



chat_app = FastAPI()

chat_app.include_router(chat.chat_router)
chat_app.include_router(auth.auth_router)
chat_app.include_router(user.user_router)
chat_app.include_router(group.group_router)
chat_app.include_router(people.people_router)


if __name__ == '__main__':
    uvicorn.run(chat_app, host='127.0.0.1', port=8001)
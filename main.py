from fastapi import FastAPI
from routes.auth_routers import router as auth_router


def main() -> FastAPI:
    app = FastAPI()

    # TODO cors
    # TODO routers
    app.include_router(auth_router)

    @app.get("/health", tags=["Health"])
    async def health():
        return {"status": "ok"}

    return app


auth = main()

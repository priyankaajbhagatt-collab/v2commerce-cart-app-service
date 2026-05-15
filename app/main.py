"""FastAPI entrypoint for v2commerce-cart-app-service."""
from fastapi import FastAPI

app = FastAPI(title="v2commerce-cart-app-service")


@app.get("/healthz")
async def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
async def root() -> dict[str, str]:
    return {
        "service": "v2commerce-cart-app-service",
        "description": "test-insights-api-finalv1",
        "product": "commerce-cart",
        "domain": "cart",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=3000, reload=False)

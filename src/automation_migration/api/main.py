from fastapi import FastAPI

app = FastAPI(title="automation-migration")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

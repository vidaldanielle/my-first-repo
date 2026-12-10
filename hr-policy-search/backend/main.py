from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from repository import get_policy_db, search_policies_db

app = FastAPI(title="HR Policy Search API")

app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"http://(localhost|127\.0\.0\.1):\d+",
    allow_methods=["GET"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "HR Policy Search API"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/policies")
def list_policies(q: str = "", category: str | None = None):
    return search_policies_db(q, category)


@app.get("/policies/{policy_id}")
def get_policy(policy_id: int):
    policy = get_policy_db(policy_id)
    if policy is None:
        raise HTTPException(status_code=404, detail="Policy not found")
    return policy
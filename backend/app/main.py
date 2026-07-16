from fastapi import FastAPI
app=FastAPI(title="GeoRAG")
@app.get("/health")
def health(): return {"status":"ok"}

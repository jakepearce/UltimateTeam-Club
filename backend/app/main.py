from fastapi import FastAPI

# Create the FastAPI application object
app = FastAPI(title = 'Ultimate Team Club API')

# Small test route so we can verify the server runs
@app.get('/health')
def health():return {'status': 'okay'}
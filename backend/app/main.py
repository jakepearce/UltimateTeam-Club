from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Create the FastAPI application object
app = FastAPI(title = 'Ultimate Team Club API')

# Temporary: allow the Vite dev server
app.add_middleware(CORSMiddleware,
                   allow_origins=["http://localhostL5173"],
                   allow_credentials=True,
                   allow_methods=["*"],
                   allow_headers=["*"],
                    )

# Small test route so we can verify the server runs
@app.get('/health')
def health():return {'status': 'okay'}
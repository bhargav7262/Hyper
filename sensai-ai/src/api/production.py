import os
from api.main import app

# Production configuration
if __name__ == "__main__":
    import uvicorn
    
    # Get port from environment variable or default to 8000
    port = int(os.environ.get("PORT", 8000))
    
    # Run the application
    uvicorn.run(
        "api.main:app",
        host="0.0.0.0",
        port=port,
        reload=False  # Disable reload in production
    )

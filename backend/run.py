import uvicorn

from app.config import settings


def main():
    if settings.USE_NGROK and settings.NGROK_AUTH_TOKEN:
        from pyngrok import ngrok

        ngrok.set_auth_token(settings.NGROK_AUTH_TOKEN)
        tunnel = ngrok.connect(8000)
        print(f"\n{'='*50}")
        print(f"  NGROK PUBLIC URL: {tunnel.public_url}")
        print(f"  API Docs:        {tunnel.public_url}/docs")
        print(f"{'='*50}\n")

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)


if __name__ == "__main__":
    main()

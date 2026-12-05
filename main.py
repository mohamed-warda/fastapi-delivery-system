from fastapi import FastAPI


app = FastAPI()



@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "fastapi delivery system",
        "version": "1.0.0"
    }



def main():
    print("Hello from fastapi-delivery-system!")


if __name__ == "__main__":
    main()

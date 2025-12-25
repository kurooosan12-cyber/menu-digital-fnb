from fastapi import FastAPI

app = FastAPI()

menu_data = [
    {"nama": "Ayam Geprek", "harga": 25000, "kategori": "pedas"},
    {"nama": "Burger Beef", "harga": 35000, "kategori": "non-pedas"},
    {"nama": "Es Teh", "harga": 8000, "kategori": "minuman"},
    {"nama": "Es Kopi Susu", "harga": 18000, "kategori": "minuman"}
]

@app.get("/")
def root():
    return {"status": "Server running"}

@app.get("/menu")
def menu():
    return menu_data

@app.get("/tanya")
def tanya(pertanyaan: str):
    p = pertanyaan.lower()

    if "pedas" in p:
        return {"jawaban": "Menu pedas kami: Ayam Geprek"}

    if "minuman" in p:
        return {"jawaban": "Minuman tersedia: Es Teh, Es Kopi Susu"}

    if "murah" in p:
        return {"jawaban": "Menu murah: Es Teh, Ayam Geprek"}

    return {"jawaban": "Silakan lihat menu atau tanya lebih spesifik"}
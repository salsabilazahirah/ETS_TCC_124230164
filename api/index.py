from fastapi import FastAPI
from typing import Optional

app = FastAPI()

# Data Produk Sepatu
shoes = [
    {
        "category_id": 1,
        "name": "Nike Air Force 1",
        "description": "Sepatu sneakers klasik dengan desain simpel dan nyaman digunakan sehari-hari.",
        "price": 1200000,
        "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=800&q=80"
    },
    {
        "category_id": 2,
        "name": "Adidas Ultraboost",
        "description": "Sepatu running dengan teknologi boost untuk kenyamanan maksimal.",
        "price": 2500000,
        "image_url": "https://images.unsplash.com/photo-1528701800489-20be3c1b2e7c?auto=format&fit=crop&w=800&q=80"
    },
    {
        "category_id": 1,
        "name": "Converse Chuck Taylor",
        "description": "Sepatu kasual legendaris dengan gaya timeless.",
        "price": 900000,
        "image_url": "https://images.unsplash.com/photo-1519744346363-d3c39d61cf07?auto=format&fit=crop&w=800&q=80"
    },
    {
        "category_id": 2,
        "name": "Puma RS-X",
        "description": "Sepatu sporty dengan desain modern dan warna mencolok.",
        "price": 1800000,
        "image_url": "https://images.unsplash.com/photo-1600185365483-26d7a4cc7519?auto=format&fit=crop&w=800&q=80"
    },
    {
        "category_id": 1,
        "name": "Vans Old Skool",
        "description": "Sepatu skate klasik dengan side stripe ikonik.",
        "price": 850000,
        "image_url": "https://images.unsplash.com/photo-1525966222134-fcfa99b8ae77?auto=format&fit=crop&w=800&q=80"
    }
]

@app.get("/")
def home():
    return {"message": "Selamat datang di API Sepatu 👟"}

# GET semua sepatu
@app.get("/shoes")
def get_all_shoes():
    return {"status": "success", "data": shoes}

# SEARCH sepatu berdasarkan nama
@app.get("/shoes/search")
def search_shoes(name: Optional[str] = None):
    if name:
        hasil_cari = [s for s in shoes if name.lower() in s["name"].lower()]
        return {"keyword": name, "results": hasil_cari}
    return {"message": "Silakan masukkan parameter nama."}

# STATS sepatu
@app.get("/shoes/stats")
def get_shoes_stats():
    prices = [s["price"] for s in shoes]
    return {
        "total_harga": sum(prices),
        "rata_rata": sum(prices) / len(prices) if prices else 0,
        "jumlah_sepatu": len(shoes)
    }

from contextlib import asynccontextmanager
from typing import List

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from config import settings
from database import Product, CartItem, create_tables, get_db


class ProductCreate(BaseModel):
    name: str
    price: float
    description: str | None = None
    stock: int


class ProductUpdate(BaseModel):
    name: str | None = None
    price: float | None = None
    description: str | None = None
    stock: int | None = None


class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    description: str | None = None
    stock: int
    in_cart: int = 0

    class Config:
        from_attributes = True


class CartItemResponse(BaseModel):
    product_id: int
    quantity: int
    name: str
    price: float


class CartUpdate(BaseModel):
    product_id: int
    delta: int  # +1 to add, -1 to remove one



@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    yield


app = FastAPI(title=settings.app_name, lifespan=lifespan)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],  # Vite dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/products/", response_model=List[ProductResponse])
async def get_products(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product))
    products = result.scalars().all()
    # Fetch cart items
    cart_result = await db.execute(select(CartItem))
    cart_items = {ci.product_id: ci.quantity for ci in cart_result.scalars().all()}
    enriched = []
    for p in products:
        pr = ProductResponse(
            id=p.id,
            name=p.name,
            price=p.price,
            description=p.description,
            stock=p.stock,
            in_cart=cart_items.get(p.id, 0),
        )
        enriched.append(pr)
    return enriched


@app.get("/products/{product_id}", response_model=ProductResponse)
async def get_product(product_id: int, db: AsyncSession = Depends(get_db)):
    db_product = await db.get(Product, product_id)
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    cart_item = await db.execute(select(CartItem).where(CartItem.product_id == product_id))
    ci = cart_item.scalars().first()
    return ProductResponse(
        id=db_product.id,
        name=db_product.name,
        price=db_product.price,
        description=db_product.description,
        stock=db_product.stock,
        in_cart=ci.quantity if ci else 0,
    )



@app.post("/products/", response_model=ProductResponse)
async def create_product(product: ProductCreate, db: AsyncSession = Depends(get_db)):
    db_product = Product(
        name=product.name,
        price=product.price,
        description=product.description,
        stock=product.stock,
    )
    db.add(db_product)
    await db.commit()
    await db.refresh(db_product)
    return ProductResponse(
        id=db_product.id,
        name=db_product.name,
        price=db_product.price,
        description=db_product.description,
        stock=db_product.stock,
        in_cart=0,
    )


@app.put("/products/{product_id}", response_model=ProductResponse)
async def update_product(
    product_id: int, product: ProductUpdate, db: AsyncSession = Depends(get_db)
):
    db_product = await db.get(Product, product_id)
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    db_product.name = product.name if product.name != None else db_product.name
    db_product.price = product.price if product.price != None else db_product.price
    db_product.description = (
        product.description if product.description != None else db_product.description
    )
    db_product.stock = product.stock if product.stock != None else db_product.stock

    await db.commit()
    await db.refresh(db_product)
    cart_item = await db.execute(select(CartItem).where(CartItem.product_id == product_id))
    ci = cart_item.scalars().first()
    return ProductResponse(
        id=db_product.id,
        name=db_product.name,
        price=db_product.price,
        description=db_product.description,
        stock=db_product.stock,
        in_cart=ci.quantity if ci else 0,
    )


@app.delete("/products/{product_id}", response_model=ProductResponse)
async def delete_product(product_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product).filter(Product.id == product_id))
    db_product = result.scalar_one_or_none()

    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    await db.delete(db_product)
    await db.commit()
    return ProductResponse(
        id=db_product.id,
        name=db_product.name,
        price=db_product.price,
        description=db_product.description,
        stock=db_product.stock,
        in_cart=0,
    )


@app.get("/cart/", response_model=List[CartItemResponse])
async def get_cart(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(CartItem))
    items = result.scalars().all()
    responses: list[CartItemResponse] = []
    for ci in items:
        p = await db.get(Product, ci.product_id)
        if p:
            responses.append(
                CartItemResponse(
                    product_id=p.id, quantity=ci.quantity, name=p.name, price=p.price
                )
            )
    return responses


@app.post("/cart/", response_model=CartItemResponse)
async def update_cart(update_req: CartUpdate, db: AsyncSession = Depends(get_db)):
    # Validate product
    product = await db.get(Product, update_req.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    # Fetch existing cart item
    result = await db.execute(
        select(CartItem).where(CartItem.product_id == update_req.product_id)
    )
    cart_item = result.scalars().first()

    if cart_item is None:
        if update_req.delta < 0:
            raise HTTPException(status_code=400, detail="Item not in cart")
        # Ensure stock
        if product.stock <= 0:
            raise HTTPException(status_code=400, detail="Out of stock")
        cart_item = CartItem(product_id=product.id, quantity=1)
        product.stock -= 1
        db.add(cart_item)
    else:
        # Adjust quantity
        if update_req.delta > 0:
            if product.stock <= 0:
                raise HTTPException(status_code=400, detail="Out of stock")
            cart_item.quantity += 1
            product.stock -= 1
        elif update_req.delta < 0:
            cart_item.quantity -= 1
            product.stock += 1
            if cart_item.quantity <= 0:
                await db.delete(cart_item)
                cart_item = None
        # delta == 0 does nothing

    await db.commit()

    if cart_item is None:
        return CartItemResponse(
            product_id=product.id, quantity=0, name=product.name, price=product.price
        )

    return CartItemResponse(
        product_id=product.id,
        quantity=cart_item.quantity,
        name=product.name,
        price=product.price,
    )




if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)

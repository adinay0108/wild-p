# from fastapi import FastAPI
# from mysite.api import users, category, product, product_image, review, subcategory, auth
# import uvicorn
#
# shop_app = FastAPI(title='Store Project')
# shop_app.include_router(users.user_router)
# shop_app.include_router(category.category_router)
# shop_app.include_router(product.product_router)
# shop_app.include_router(product_image.ProductImage_router)
# shop_app.include_router(review.review_router)
# shop_app.include_router(subcategory.subcategory_router)
# shop_app.include_router(auth.auth_router)
#
#
# if __name__ == '__main__':
#     uvicorn.run(shop_app, host= '127.0.0.1', port=8001)

from fastapi import FastAPI
from mysite.api import (
    users,
    category,
    product,
    product_image,
    review,
    subcategory,
    auth
)

app = FastAPI(title="FastAPI")

app.include_router(users.user_router)
app.include_router(category.category_router)
app.include_router(product.product_router)
app.include_router(product_image.ProductImage_router)
app.include_router(review.review_router)
app.include_router(subcategory.subcategory_router)
app.include_router(auth.auth_router)


# @app.get("/")
# async def root():
#     return {"message": "Store API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8001,
        reload=True
    )
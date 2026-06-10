from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import ProductImage
from mysite.database.schema import ProductImageOutSchema, ProductImageInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

ProductImage_router = APIRouter(prefix='/product_images', tags=['ProductImage_CRUD'])



async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@ProductImage_router.post('/', response_model=ProductImageOutSchema)
async def product_image_create(user: ProductImageInputSchema, db: Session = Depends(get_db)):
    ProductImage_db = ProductImage(**user.dict())
    db.add(ProductImage_db)
    db.commit()
    db.refresh(ProductImage_db)
    return ProductImage_db

@ProductImage_router.get('/', response_model=List[ProductImageOutSchema])
async def product_image_list( db: Session = Depends(get_db)):
    return db.query(ProductImage).all()

@ProductImage_router.get('/{product_id}', response_model=ProductImageOutSchema)
async def product_image_detail(product_image_id:int, db: Session = Depends(get_db)):
    product_image_db = db.query(ProductImage).filter(ProductImage.id==product_image_id).first()


    if not product_image_db:
        raise HTTPException(detail='Нет такой информации', status_code=400)
    return product_image_db

@ProductImage_router.put('/{product_id}/')
async def update_ProductImage(product_image_id: int, product: ProductImageInputSchema,
                          db: Session = Depends(get_db)):
    product_image_db = db.query(ProductImage).filter(ProductImage.id == product_image_id).first()

    if not product_image_db:
        raise HTTPException(detail='Нет такой информации', status_code=400)
    for product_image_key, product_image_value in product.dict().items():
        setattr(product_image_db, product_image_key, product_image_value)

    db.commit()
    db.refresh(product_image_db)
    return {'message': 'категории поменялсь'}

@ProductImage_router.delete('/{product_image_id}/', response_model=dict)
async def delete_ProductImage(product_image_id: int, db: Session = Depends(get_db)):
    product_image_db = db.query(ProductImage).filter(ProductImage.id == product_image_id).first()

    if not product_image_db:
        raise HTTPException(detail='Нет такой информации', status_code=400)

    db.delete(product_image_db)
    db.commit()
    return {'message': 'категории удалились'}
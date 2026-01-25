from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import exists, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from car_api.core.database import get_session
from car_api.core.security import get_current_user, verify_car_ownership
from car_api.models import Brand, Car, FuelType, TransmissionType, User
from car_api.schemas.cars import (
    CarListPublicSchema,
    CarPublicSchema,
    CarSchema,
    CarUpdateSchema,
)

router = APIRouter()


@router.post(
    path='/',
    status_code=status.HTTP_201_CREATED,
    response_model=CarPublicSchema,
    summary='Create new car',
)
async def create_car(
    car: CarSchema,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_session),
):
    plate_exists = await db.scalar(
        select(exists().where(Car.plate == car.plate))
    )

    if plate_exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Plate already exists',
        )

    brand_exists = await db.scalar(
        select(exists().where(Brand.id == car.brand_id))
    )

    if not brand_exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Brand not found',
        )

    owner_exists = await db.scalar(
        select(exists().where(User.id == car.owner_id))
    )

    if not owner_exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Owner not found',
        )

    db_car = Car(
        model=car.model,
        factory_year=car.factory_year,
        model_year=car.model_year,
        color=car.color,
        plate=car.plate,
        fuel_type=car.fuel_type,
        transmission=car.transmission,
        price=car.price,
        description=car.description,
        is_available=car.is_available,
        brand_id=car.brand_id,
        owner_id=car.owner_id,
    )

    db.add(db_car)
    await db.commit()
    await db.refresh(db_car)

    result = await db.execute(
        select(Car)
        .options(selectinload(Car.brand), selectinload(Car.owner))
        .where(Car.id == db_car.id)
    )

    car_with_relations = result.scalar_one()

    return car_with_relations


@router.get(
    path='/',
    status_code=status.HTTP_200_OK,
    response_model=CarListPublicSchema,
    summary='List cars',
)
async def list_cars(
    offset: int = Query(0, ge=0, description='Number of records to skip'),
    limit: int = Query(100, ge=1, le=100, description='Number of records'),
    search: Optional[str] = Query(
        None, description='Search by model, color or plate'
    ),
    brand_id: Optional[int] = Query(None, description='Filter by brand'),
    owner_id: Optional[int] = Query(None, description='Filter by owner'),
    fuel_type: Optional[FuelType] = Query(
        None, description='Filter by fuel type'
    ),
    transmission: Optional[TransmissionType] = Query(
        None, description='Filter by transmission type'
    ),
    is_available: Optional[bool] = Query(
        None, description='Filter by availability'
    ),
    min_price: Optional[float] = Query(None, description='Minimum price'),
    max_price: Optional[float] = Query(None, description='Maximum price'),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_session),
):
    query = select(Car).options(
        selectinload(Car.brand), selectinload(Car.owner)
    )

    if search:
        search_filter = f'%{search}%'
        query = query.where(
            (Car.model.ilike(search_filter))
            | (Car.color.ilike(search_filter))
            | (Car.plate.ilike(search_filter))
        )

    if brand_id is not None:
        query = query.where(Car.brand_id == brand_id)

    if owner_id is not None:
        query = query.where(Car.owner_id == owner_id)

    if fuel_type is not None:
        query = query.where(Car.fuel_type == fuel_type)

    if transmission is not None:
        query = query.where(Car.transmission == transmission)

    if is_available is not None:
        query = query.where(Car.is_available == is_available)

    if min_price is not None:
        query = query.where(Car.price >= min_price)

    if max_price is not None:
        query = query.where(Car.price <= max_price)

    query = query.offset(offset).limit(limit)

    result = await db.execute(query)
    cars = result.scalars().all()

    return {
        'cars': cars,
        'offset': offset,
        'limit': limit,
    }


@router.get(
    path='/{car_id}',
    status_code=status.HTTP_200_OK,
    response_model=CarPublicSchema,
    summary='Find car by ID',
)
async def get_car(
    car_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_session),
):
    result = await db.execute(
        select(Car)
        .options(selectinload(Car.brand), selectinload(Car.owner))
        .where(Car.id == car_id)
    )

    car = result.scalar_one_or_none()

    if not car:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Car not found',
        )

    verify_car_ownership(current_user, car.owner_id)

    return car


@router.put(
    path='/{car_id}',
    status_code=status.HTTP_200_OK,
    response_model=CarPublicSchema,
    summary='Update car',
)
async def update_car(
    car_id: int,
    car_update: CarUpdateSchema,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_session),
):
    car = await db.get(Car, car_id)

    if not car:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Car not found',
        )

    verify_car_ownership(current_user, car.owner_id)

    update_data = car_update.model_dump(exclude_unset=True)

    if 'plate' in update_data and update_data['plate'] != car.plate:
        plate_exists = await db.scalar(
            select(
                exists().where(
                    (Car.plate == update_data['plate']) & (Car.id != car_id)
                )
            )
        )

        if plate_exists:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail='Plate already exists',
            )

    if 'brand_id' in update_data:
        brand_exists = await db.scalar(
            select(exists().where(Brand.id == update_data['brand_id']))
        )

        if not brand_exists:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail='Brand not found',
            )

    if 'owner_id' in update_data:
        owner_exists = await db.scalar(
            select(exists().where(User.id == update_data['owner_id']))
        )

        if not owner_exists:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail='Owner not found',
            )

    for field, value in update_data.items():
        setattr(car, field, value)

    await db.commit()
    await db.refresh(car)

    result = await db.execute(
        select(Car)
        .options(selectinload(Car.brand), selectinload(Car.owner))
        .where(Car.id == car_id)
    )
    car_with_relations = result.scalar_one()

    return car_with_relations


@router.delete(
    path='/{car_id}',
    status_code=status.HTTP_204_NO_CONTENT,
    summary='Delete car',
)
async def delete_car(
    car_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_session),
):
    car = await db.get(Car, car_id)

    if not car:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Car not found',
        )

    verify_car_ownership(current_user, car.owner_id)

    await db.delete(car)
    await db.commit()

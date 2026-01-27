import pytest
from sqlalchemy import select

from car_api.models import User


@pytest.mark.asyncio
async def test_create_user(session):
    new_user = User(
        username='Vinicius',
        email='vinicius@example.com',
        password='password123',
    )

    session.add(new_user)
    await session.commit()

    user = await session.scalar(
        select(User).where(User.email == new_user.email)
    )

    new_user_data = {
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'password': user.password,
    }

    assert new_user_data == {
        'id': 1,
        'username': 'Vinicius',
        'email': 'vinicius@example.com',
        'password': 'password123',
    }

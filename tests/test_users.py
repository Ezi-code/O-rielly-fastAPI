"""Test user endpoints."""


def test_register_user(client):
    """Test user registration."""
    response = client.post(
        "/api/users/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "securepassword123",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"
    assert "id" in data


def test_register_duplicate_user(client):
    """Test registering duplicate user."""
    # First registration
    client.post(
        "/api/users/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "securepassword123",
        },
    )

    # Second registration with same username
    response = client.post(
        "/api/users/register",
        json={
            "username": "testuser",
            "email": "another@example.com",
            "password": "securepassword123",
        },
    )
    assert response.status_code == 409


def test_login_user(client):
    """Test user login."""
    # Register user first
    client.post(
        "/api/users/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "securepassword123",
        },
    )

    # Login
    response = client.post(
        "/api/users/login",
        json={
            "username": "testuser",
            "password": "securepassword123",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert "token" in data
    assert "user" in data
    assert data["token"]["token_type"] == "bearer"


def test_get_current_user(client):
    """Test getting current user."""
    # Register and login
    client.post(
        "/api/users/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "securepassword123",
        },
    )

    login_response = client.post(
        "/api/users/login",
        json={
            "username": "testuser",
            "password": "securepassword123",
        },
    )

    token = login_response.json()["token"]["access_token"]

    # Get current user
    response = client.get(
        "/api/users/me",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "sub" in data
    assert "jti" in data

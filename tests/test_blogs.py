"""Test blog endpoints."""


def test_create_post(client):
    """Test creating a blog post."""
    # Register and login first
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

    # Create post
    response = client.post(
        "/api/blogs/posts",
        json={
            "title": "Test Post",
            "content": "This is a test post content",
        },
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Post"
    assert data["content"] == "This is a test post content"
    assert "id" in data


def test_get_posts(client):
    """Test getting all posts."""
    response = client.get("/api/blogs/posts")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_single_post(client):
    """Test getting a single post."""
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

    # Create post
    create_response = client.post(
        "/api/blogs/posts",
        json={
            "title": "Test Post",
            "content": "This is a test post content",
        },
        headers={"Authorization": f"Bearer {token}"},
    )

    post_id = create_response.json()["id"]

    # Get post
    response = client.get(f"/api/blogs/posts/{post_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == post_id


def test_update_post(client):
    """Test updating a post."""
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

    # Create post
    create_response = client.post(
        "/api/blogs/posts",
        json={
            "title": "Test Post",
            "content": "This is a test post content",
        },
        headers={"Authorization": f"Bearer {token}"},
    )

    post_id = create_response.json()["id"]

    # Update post
    response = client.patch(
        f"/api/blogs/posts/{post_id}",
        json={
            "title": "Updated Post",
            "content": "This is updated content",
        },
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Post"


def test_delete_post(client):
    """Test deleting a post."""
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

    # Create post
    create_response = client.post(
        "/api/blogs/posts",
        json={
            "title": "Test Post",
            "content": "This is a test post content",
        },
        headers={"Authorization": f"Bearer {token}"},
    )

    post_id = create_response.json()["id"]

    # Delete post
    response = client.delete(
        f"/api/blogs/posts/{post_id}",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 204

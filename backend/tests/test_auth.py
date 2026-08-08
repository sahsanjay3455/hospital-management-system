def test_admin_login(
    client,
    create_test_users,
):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "admin@test.com",
            "password": "Admin@123",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"

    assert data["user"]["username"] == "testadmin"
    assert data["user"]["role"] == "ADMIN"


def test_volunteer_login(
    client,
    create_test_users,
):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "volunteer@test.com",
            "password": "Volunteer@123",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"

    assert data["user"]["username"] == "testvolunteer"
    assert data["user"]["role"] == "VOLUNTEER"


def test_login_wrong_password(
    client,
    create_test_users,
):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "admin@test.com",
            "password": "WrongPassword",
        },
    )

    assert response.status_code == 401

    assert response.json()["detail"] == (
        "Invalid email or password"
    )


def test_login_unknown_email(
    client,
    create_test_users,
):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "unknown@test.com",
            "password": "Admin@123",
        },
    )

    assert response.status_code == 401

    assert response.json()["detail"] == (
        "Invalid email or password"
    )


def test_me_requires_authentication(
    client,
):
    response = client.get(
        "/api/v1/auth/me"
    )

    assert response.status_code == 401


def test_me_with_valid_token(
    client,
    create_test_users,
):
    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "admin@test.com",
            "password": "Admin@123",
        },
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    response = client.get(
        "/api/v1/auth/me",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["username"] == "testadmin"
    assert data["email"] == "admin@test.com"
    assert data["role"] == "ADMIN"
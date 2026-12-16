"""Authentication, session, and CSRF tests."""

from tests.conftest import extract_csrf


def register_via_client(client, full_name, email, password):
    page = client.get("/register")
    csrf = extract_csrf(page.data)
    return client.post(
        "/register",
        data={
            "csrf_token": csrf,
            "full_name": full_name,
            "email": email,
            "password": password,
        },
        follow_redirects=True,
    )


def login_via_client(client, email, password):
    page = client.get("/login")
    csrf = extract_csrf(page.data)
    return client.post(
        "/login",
        data={"csrf_token": csrf, "email": email, "password": password},
        follow_redirects=True,
    )


def test_registration_and_login_success(client):
    reg_res = register_via_client(client, "Fictional Student", "student1@example.edu", "PassWord#2026")
    assert reg_res.status_code == 200
    assert b"Account created successfully" in reg_res.data

    login_res = login_via_client(client, "student1@example.edu", "PassWord#2026")
    assert login_res.status_code == 200
    assert b"My Study Tasks (0)" in login_res.data


def test_duplicate_email_rejected(client):
    register_via_client(client, "Fictional Student", "dup@example.edu", "PassWord#2026")
    page = client.get("/register")
    csrf = extract_csrf(page.data)
    dup_res = client.post(
        "/register",
        data={
            "csrf_token": csrf,
            "full_name": "Another Student",
            "email": "dup@example.edu",
            "password": "PassWord#2026",
        },
    )
    assert dup_res.status_code == 400
    assert b"already exists" in dup_res.data


def test_invalid_registration_input(client):
    page = client.get("/register")
    csrf = extract_csrf(page.data)
    res = client.post(
        "/register",
        data={
            "csrf_token": csrf,
            "full_name": "A",
            "email": "not-an-email",
            "password": "short",
        },
    )
    assert res.status_code == 400


def test_login_failure_wrong_password(client):
    register_via_client(client, "Fictional Student", "student2@example.edu", "PassWord#2026")
    page = client.get("/login")
    csrf = extract_csrf(page.data)
    res = client.post(
        "/login",
        data={"csrf_token": csrf, "email": "student2@example.edu", "password": "WrongPassword"},
    )
    assert res.status_code == 401
    assert b"Invalid email or password." in res.data


def test_logout_blocks_dashboard(client):
    register_via_client(client, "Fictional Student", "student3@example.edu", "PassWord#2026")
    dash = login_via_client(client, "student3@example.edu", "PassWord#2026")
    csrf = extract_csrf(dash.data)

    logout_res = client.post("/logout", data={"csrf_token": csrf}, follow_redirects=True)
    assert logout_res.status_code == 200
    assert b"logged out securely" in logout_res.data

    blocked = client.get("/dashboard")
    assert blocked.status_code == 302


def test_unauthenticated_access_redirects(client):
    res = client.get("/dashboard")
    assert res.status_code == 302
    assert "/login" in res.headers["Location"]


def test_csrf_protection_blocks_missing_token(client):
    res = client.post(
        "/login",
        data={"email": "student1@example.edu", "password": "PassWord#2026"},
    )
    assert res.status_code == 403

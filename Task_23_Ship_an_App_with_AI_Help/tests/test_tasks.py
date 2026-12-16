"""Study task CRUD, validation, and user isolation tests."""

from tests.conftest import extract_csrf
from tests.test_auth import login_via_client, register_via_client


def test_add_update_toggle_and_delete_task(client):
    register_via_client(client, "User One", "u1@example.edu", "PassWord#2026")
    dash = login_via_client(client, "u1@example.edu", "PassWord#2026")
    csrf = extract_csrf(dash.data)

    # Add task
    add_res = client.post(
        "/tasks",
        data={
            "csrf_token": csrf,
            "title": "Practice Flask Testing",
            "subject": "Web Dev",
            "priority": "High",
            "due_date": "2026-12-25",
        },
        follow_redirects=True,
    )
    assert add_res.status_code == 200
    assert b"Practice Flask Testing" in add_res.data

    # Toggle completed
    csrf = extract_csrf(add_res.data)
    tog_res = client.post("/tasks/1/toggle", data={"csrf_token": csrf}, follow_redirects=True)
    assert tog_res.status_code == 200
    assert b"Completed" in tog_res.data

    # Update task
    csrf = extract_csrf(tog_res.data)
    upd_res = client.post(
        "/tasks/1/update",
        data={
            "csrf_token": csrf,
            "title": "Practice Pytest Fixtures",
            "subject": "Testing",
            "priority": "Medium",
            "due_date": "2026-12-28",
            "completed": "on",
        },
        follow_redirects=True,
    )
    assert upd_res.status_code == 200
    assert b"Practice Pytest Fixtures" in upd_res.data

    # Delete task
    csrf = extract_csrf(upd_res.data)
    del_res = client.post("/tasks/1/delete", data={"csrf_token": csrf}, follow_redirects=True)
    assert del_res.status_code == 200
    assert b"No study tasks yet" in del_res.data


def test_invalid_task_input_rejected(client):
    register_via_client(client, "User One", "u2@example.edu", "PassWord#2026")
    dash = login_via_client(client, "u2@example.edu", "PassWord#2026")
    csrf = extract_csrf(dash.data)

    bad_res = client.post(
        "/tasks",
        data={
            "csrf_token": csrf,
            "title": "   ",
            "subject": "Math",
            "priority": "Medium",
        },
    )
    assert bad_res.status_code == 400
    assert b"Task title must be between 1 and 120 characters." in bad_res.data


def test_user_data_isolation(app):
    client_a = app.test_client()
    client_b = app.test_client()

    register_via_client(client_a, "Alice Demo", "alice@example.edu", "PassWord#2026")
    dash_a = login_via_client(client_a, "alice@example.edu", "PassWord#2026")
    csrf_a = extract_csrf(dash_a.data)
    client_a.post(
        "/tasks",
        data={
            "csrf_token": csrf_a,
            "title": "Alice Private Study Task",
            "subject": "Biology",
            "priority": "High",
            "due_date": "",
        },
        follow_redirects=True,
    )

    register_via_client(client_b, "Bob Demo", "bob@example.edu", "PassWord#2026")
    dash_b = login_via_client(client_b, "bob@example.edu", "PassWord#2026")
    assert b"Alice Private Study Task" not in dash_b.data

    csrf_b = extract_csrf(dash_b.data)
    # Bob attempting to update or delete Alice's task ID 1 must receive 404
    upd_other = client_b.post(
        "/tasks/1/update",
        data={
            "csrf_token": csrf_b,
            "title": "Hacked",
            "subject": "None",
            "priority": "Low",
            "due_date": "",
        },
    )
    assert upd_other.status_code == 404

    del_other = client_b.post("/tasks/1/delete", data={"csrf_token": csrf_b})
    assert del_other.status_code == 404

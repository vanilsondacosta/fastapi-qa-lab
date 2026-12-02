from http import HTTPStatus


def test_root_must_return_hello_world(client):
    response = client.get('/')

    assert response.json() == {'message': 'Olá, mundo!'}
    assert response.status_code == HTTPStatus.OK


def test_create_user(client):
    response = client.post(
        '/users/',
        json={
            'userName': 'Vanilson',
            'userEmail': 'vanilson@gmail.com',
            'userPassword': '12345',
        },
    )

    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == {
        'userName': 'Vanilson',
        'userEmail': 'vanilson@gmail.com',
        'userId': 1,
    }


def test_read_users(client):
    client.post(
        '/users/',
        json={
            'userName': 'Vanilson',
            'userEmail': 'vanilson@gmail.com',
            'userPassword': '12345',
        },
    )

    response = client.get('/users/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == [
        {
            'userName': 'Vanilson',
            'userEmail': 'vanilson@gmail.com',
            'userId': 1,
        }
    ]
    assert 'userPassword' not in response.json()[0]

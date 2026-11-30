# Юлия Волостных, 50-я когорта - Финальный проект. Инженер по тестированию плюс

import sender_stand_request


def test_get_order_by_track():
    # Создаем заказ
    response = sender_stand_request.post_new_order()
    assert response.status_code == 201

    # Сохраняем трек-номер заказа
    track = response.json()["track"]

    # Получаем заказ по трек-номеру
    order_response = sender_stand_request.get_order_by_track(track)

    # Проверяем код ответа
    assert order_response.status_code == 200
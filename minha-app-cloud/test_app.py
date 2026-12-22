from app import app


def test_health_retorna_aluno_id():
    resposta = app.test_client().get("/health")

    assert resposta.status_code == 200
    # Falha proposital (Lab 2): o valor correto e "aluno-6975"
    assert resposta.get_json() == {"status": "ok", "aluno_id": "aluno-0000"}


def test_put_item_sem_nome_retorna_400():
    resposta = app.test_client().put("/itens/1", json={})

    assert resposta.status_code == 400


def test_put_item_com_nome_retorna_200():
    resposta = app.test_client().put("/itens/1", json={"nome": "caneta"})

    assert resposta.status_code == 200
    assert resposta.get_json() == {"id": "1", "nome": "caneta"}

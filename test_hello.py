from hello import saudacao


def test_saudacao_contem_nome():
    assert "Mundo" in saudacao("Mundo")


def test_saudacao_mensagem_completa():
    assert saudacao("Ana") == "Ola, Ana! Bem-vindo ao seu primeiro projeto no GitHub."

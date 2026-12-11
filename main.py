from app import app

if __name__ == "__main__":
    # 127.0.0.1: só este computador abre o sistema; ninguém da rede consegue acessar.
    app.run(
        debug=True,
        host="127.0.0.1"
    )

    # Para testar no celular (na mesma rede Wi-Fi): comente o app.run de cima, descomente este
    # e abra http://<IP do computador>:5000 no celular. O debug fica desligado porque as
    # páginas de erro dele mostram o código do sistema a quem acessar. Só em rede de
    # confiança; depois do teste, volte para o de cima.
    # app.run(
    #     debug=False,
    #     host="0.0.0.0"
    # )
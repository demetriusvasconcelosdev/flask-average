# Calculadora: Rota de Média

Calculate the arithmetic mean of a JSON array through a Flask endpoint.

## Run locally

Use Python 3.12 in a virtual environment. Run `pip install -r requirements.txt`, `python check.py` and `flask --app app run`.

Local learning service. See [check.py](check.py) for sample requests.

## Project structure

The service package separates statistics rules from the web entry point. 

## Verification

Run `python check.py` using the dependencies in requirements.txt.

<!-- fluxo -->
## Cálculo de médias

Envie 5, 7 e 9 para obter média 7. Repita a operação com uma lista vazia para conferir a resposta 400.

### Regras de negócio

- A entrada pode ser uma lista ou um objeto com a chave `numbers`.
- A lista deve ter pelo menos um número finito. Booleanos, textos e valores com módulo acima de 10¹⁰⁰ são rejeitados.

### Fluxo HTTP verificado

| Etapa | Ação | Requisição | HTTP |
| ---: | --- | --- | ---: |
| 1 | Calcular a média | `POST /calculator_4` | 200 |
| 2 | Lista vazia | `POST /calculator_4` | 400 |

### Swagger e exemplos

O [contrato OpenAPI](docs/fluxo/openapi.json) reúne as operações do exemplo e as respostas da execução local em `http://127.0.0.1:5000`.

<details>
<summary>Abrir o contrato no Swagger UI local</summary>

Na raiz do repositório, execute o comando abaixo e abra [o Swagger UI](http://127.0.0.1:8091). O contêiner serve a documentação. Inicie a aplicação separadamente para consultar as rotas. As chamadas pelo navegador dependem das permissões de origem da API.

```sh
docker run --rm -p 127.0.0.1:8091:8080 \
  -v "$PWD/docs/fluxo:/exemplos:ro" \
  -e SWAGGER_JSON=/exemplos/openapi.json swaggerapi/swagger-ui
```

</details>

**1. Swagger UI com as operações de cálculo de médias**

![Swagger UI com as operações de cálculo de médias](docs/fluxo/1.png)

**2. Calcular a média no Swagger UI**

![Calcular a média no Swagger UI](docs/fluxo/2.png)
<!-- /fluxo -->

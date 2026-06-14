from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)
Swagger(app)

# Список киносеансов
movies = [
    {
        "id": 1,
        "movie": "<Брат>",
        "hall": 1,
        "duration": 169,
        "price": 450,
        "time": "18:00"
    },
    {
        "id": 2,
        "movie": "Из вне",
        "hall": 2,
        "duration": 155,
        "price": 500,
        "time": "20:00"
    }
]


@app.route("/")
def home():
    return "Cinema API"


# Получение всех киносеансов и описание для АПИ для сваггера
@app.route("/movies", methods=["GET"])
def get_movies():
    """
    Получить список киносеансов
    ---
    responses:
      200:
        description: Список киносеансов
    """
    return jsonify(movies)


# Добавление нового киносеанса
@app.route("/movies", methods=["POST"])
def add_movie():
    """
    Добавить киносеанс
    ---
    parameters:
      - in: body
        name: movie
        schema:
          type: object
          properties:
            movie:
              type: string
            hall:
              type: integer
            duration:
              type: integer
            price:
              type: integer
            time:
              type: string
    responses:
      200:
        description: Киносеанс добавлен
    """

    data = request.json

    new_movie = {
        "id": len(movies) + 1,
        "movie": data["movie"],
        "hall": data["hall"],
        "duration": data["duration"],
        "price": data["price"],
        "time": data["time"]
    }


    movies.append(new_movie)

    return jsonify(new_movie)


# Обновление данных киносеанса по id
@app.route("/movies/<int:id>", methods=["PUT"])
def update_movie(id):
    """
    Изменить киносеанс
    ---
    parameters:
      - name: id
        in: path
        type: integer
        required: true
      - in: body
        name: movie
        schema:
          type: object
    responses:
      200:
        description: Киносеанс обновлен
    """

    data = request.json

    for movie in movies:
        if movie["id"] == id:
            movie["movie"] = data["movie"]
            movie["hall"] = data["hall"]
            movie["duration"] = data["duration"]
            movie["price"] = data["price"]
            movie["time"] = data["time"]

            return jsonify(movie)

    return jsonify({"error": "Movie not found"})


# Удаление киносеанса по id
@app.route("/movies/<int:id>", methods=["DELETE"])
def delete_movie(id):
    """
    Удалить киносеанс
    ---
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Киносеанс удален
    """

    for movie in movies:
        if movie["id"] == id:
            movies.remove(movie)
            return jsonify({"message": "Movie deleted"})

    return jsonify({"error": "Movie not found"})


# Сортировка списка киносеансов по выбранному полю
@app.route("/movies/sort/<field>", methods=["GET"])
def sort_movies(field):
    """
    Сортировка киносеансов
    ---
    parameters:
      - name: field
        in: path
        type: string
        required: true
    responses:
      200:
        description: Отсортированный список киносеансов
    """

    try:
        return jsonify(sorted(movies, key=lambda x: x[field]))
    except KeyError:
        return jsonify({"error": "Wrong field"})


# Поиск минимальной цены билета
@app.route("/movies/min_price", methods=["GET"])
def min_price():
    """
    Минимальная цена билета
    ---
    responses:
      200:
        description: Минимальная цена
    """

    return jsonify({
        "min_price": min(movie["price"] for movie in movies)
    })


# Поиск максимальной цены билета
@app.route("/movies/max_price", methods=["GET"])
def max_price():
    """
    Максимальная цена билета
    ---
    responses:
      200:
        description: Максимальная цена
    """

    return jsonify({
        "max_price": max(movie["price"] for movie in movies)
    })


# Вычисление средней цены билета
@app.route("/movies/avg_price", methods=["GET"])
def avg_price():
    """
    Средняя цена билета
    ---
    responses:
      200:
        description: Средняя цена
    """

    prices = [movie["price"] for movie in movies]

    return jsonify({
        "avg_price": sum(prices) / len(prices)
    })


# Запуск веб-сервиса
if __name__ == "__main__":
    app.run(debug=True)
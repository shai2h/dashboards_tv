from FastAPI import fastapi


app = fastapi()


@app.get("/dashboard")
def dashboard():
    """
    Возвращает список всех дашбордов
    """
    pass


@app.get("/dashboard/{id}/images")
def dashboard(id: int):
    """
    Возвращает список всех изображений для дашборда
    """
    pass


@app.get("/dashboard/{id}/ping")
def dashboard(id: int):
    """
    Обновляет статус ТВ
    """
    pass


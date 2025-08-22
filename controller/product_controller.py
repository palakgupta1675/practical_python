from app import app
@app.route("/product/add")
def p_add():
    return "this is product adding page"
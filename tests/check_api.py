"""Run against a disposable running store. Test orders remain in the database."""
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

collection = Path(__file__).resolve().parents[1] / "OnlineStore.postman_collection.json"
variables = {"baseUrl": "http://127.0.0.1:8000", "run": str(time.time_ns())}


def render(text):
    for key, value in variables.items():
        text = text.replace("{{" + key + "}}", str(value))
    return text


def call(method, url, body=None):
    request = Request(render(url), render(body).encode() if body else None,
                      {"Content-Type": "application/json"}, method=method)
    try:
        response = urlopen(request, timeout=10)
    except HTTPError as error:
        response = error
    with response:
        return response.status, json.loads(response.read() or b"null")


def run():
    cases = json.loads(collection.read_text(encoding="utf8"))["item"]
    for case in cases:
        request = case["request"]
        status, data = call(request["method"], request["url"], request.get("body", {}).get("raw"))
        tests = case["event"][0]["script"]["exec"]
        expected = int(re.search(r"status\((\d+)\)", tests[0])[1])
        assert status == expected, (case["name"], status, data)
        for test in tests[1:]:
            if "collectionVariables.set" in test:
                variables[test.split('"')[1]] = data["id"]
            else:
                field = test.split('"')[1]
                actual = len(data["items"]) if field == "items.length" else data[field]
                assert actual == json.loads(test.split(".eql(")[1].split(")")[0]), case["name"]
    print(len(cases), "collection requests passed")

    cart = json.dumps({"customer_id": variables["user"],
                       "items": [{"product_id": variables["b"], "quantity": 2}]})
    with ThreadPoolExecutor(2) as pool:
        results = list(pool.map(lambda _: call("POST", "{{baseUrl}}/orders/", cart), range(2)))
    assert sorted(status for status, _ in results) == [201, 409], results
    order = next(data for status, data in results if status == 201)
    url = "{{baseUrl}}/orders/" + str(order["id"])
    for state in ("Confirmed", "Processing", "Shipped", "Delivered"):
        assert call("PATCH", url + "/status", json.dumps({"status": state}))[0] == 200
    assert call("PATCH", url + "/cancel")[0] == 409
    assert call("GET", "{{baseUrl}}/products/{{b}}")[1]["stock_quantity"] == 0
    print("Concurrent checkout and delivery checks passed")


if __name__ == "__main__":
    run()

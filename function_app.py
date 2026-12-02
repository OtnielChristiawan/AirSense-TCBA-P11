
import azure.functions as func
import json
import math
from aqi import kategori_pm25

app = func.FunctionApp(
    http_auth_level=func.AuthLevel.ANONYMOUS
)


@app.route(route="kategori", methods=["GET"])
def kategori(req: func.HttpRequest) -> func.HttpResponse:

    try:
        pm25 = float(req.params.get("pm25", ""))

        if not math.isfinite(pm25):
            raise ValueError("PM2.5 harus berupa angka valid")

        hasil = kategori_pm25(pm25)

        return func.HttpResponse(
            json.dumps({
                "pm25": pm25,
                "kategori": hasil
            }),
            mimetype="application/json",
            status_code=200
        )

    except ValueError:
        return func.HttpResponse(
            json.dumps({
                "error": "PM2.5 harus berupa angka non-negatif"
            }),
            mimetype="application/json",
            status_code=400
        )

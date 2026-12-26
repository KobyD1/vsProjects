from flask import Flask, render_template_string
import boto3
from botocore.exceptions import EndpointConnectionError, ClientError

app = Flask(__name__)

ENDPOINT = "http://localhost:5000"

HTML = """
<!doctype html>
<html lang="he" dir="rtl">
<head>
  <meta charset="utf-8">
  <title>ניטור Moto דרך run_instances</title>
  <style>
    body { font-family: Arial, sans-serif; background: #0f172a; color: #f8fafc; text-align: center; padding: 40px; }
    .card { max-width: 620px; margin: auto; background: #1e293b; border-radius: 16px; padding: 32px; box-shadow: 0 10px 30px rgba(0,0,0,.35); }
    .badge { display: inline-block; padding: 12px 28px; border-radius: 999px; font-size: 26px; font-weight: bold; margin: 16px 0; }
    .up { background: #16a34a; color: #fff; }
    .down { background: #dc2626; color: #fff; }
    .box { background: #0f172a; border-radius: 10px; padding: 16px; font-family: monospace; direction: ltr; text-align: left; margin-top: 18px; }
    button { background: #38bdf8; color: #0f172a; border: none; padding: 12px 22px; border-radius: 10px; font-size: 16px; font-weight: bold; cursor: pointer; }
  </style>
</head>
<body>
  <div class="card">
    <h1>בדיקת תלות: <code>run_instances</code> מול Moto</h1>
    <div class="badge {{ 'up' if ok else 'down' }}">{{ 'SERVER UP' if ok else 'SERVER DOWN' }}</div>
    <p>{{ summary }}</p>
    <button onclick="location.reload()">בדוק שוב עכשיו</button>
    <div class="box">{{ details }}</div>
  </div>
</body>
</html>
"""

@app.route("/")
def index():
    ec2 = boto3.client(
        "ec2",
        endpoint_url=ENDPOINT,
        region_name="us-east-1",
        aws_access_key_id="test",
        aws_secret_access_key="test",
    )
    try:
        resp = ec2.run_instances(
            ImageId="ami-12345678",
            MinCount=1,
            MaxCount=1,
            InstanceType="t3.micro",
        )
        inst_id = resp["Instances"][0]["InstanceId"]
        return render_template_string(
            HTML,
            ok=True,
            summary="הפקודה run_instances הצליחה – שרת Moto זמין.",
            details=f"POST {ENDPOINT} -> 200 OK | InstanceId={inst_id}",
        )
    except EndpointConnectionError as e:
        return render_template_string(
            HTML,
            ok=False,
            summary="הפקודה run_instances נכשלה – השרת לא עובד.",
            details=f"EndpointConnectionError: {e}",
        )
    except ClientError as e:
        return render_template_string(
            HTML,
            ok=False,
            summary="השרת החזיר שגיאת AWS API.",
            details=str(e),
        )

if __name__ == "__main__":
    app.run(port=5050, debug=False)

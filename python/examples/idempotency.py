import os

from reportei_connect import Connect

client = Connect().with_customer_token(os.environ["CUSTOMER_TOKEN"])

response = client.posts.with_response.create_post(
    customer_integration=os.environ["CONNECTION_UUID"],
    external_reference="campaign-42",
    format="feed",
    caption="Novidades da semana",
    media=[{"type": "image", "url": "https://file.connect.reportei.com/m/photo.jpg"}],
    request_options={"idempotency_key": "campaign-42-feed"},
)

print(response.data["post"]["status"], response.idempotent_replay)

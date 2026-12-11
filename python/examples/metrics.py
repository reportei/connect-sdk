import os
import uuid

from reportei_connect import Connect

client = Connect().with_customer_token(os.environ["CUSTOMER_TOKEN"])

for connection in client.customer_integrations.list_customer_integrations_all(status="active"):
    result = client.metrics.get_metrics(
        customer_integration=connection["uuid"],
        start="2026-11-01",
        end="2026-11-30",
        metrics=[
            {
                "id": str(uuid.uuid4()),
                "reference_key": "ig:story_replies",
                "component": "number_v1",
                "metrics": ["replies"],
            }
        ],
    )
    print(connection["source_name"], result["data"])

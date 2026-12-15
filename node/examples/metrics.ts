import { randomUUID } from "node:crypto";
import { Connect } from "@reportei/connect";

const client = new Connect().withCustomerToken(process.env.CUSTOMER_TOKEN!);

for await (const connection of client.customerIntegrations.listCustomerIntegrationsAll({ status: "active" })) {
  const { data } = await client.metrics.getMetrics({
    customer_integration: connection.uuid,
    start: "2026-11-01",
    end: "2026-11-30",
    metrics: [{ id: randomUUID(), reference_key: "ig:story_replies", component: "number_v1", metrics: ["replies"] }],
  });
  console.log(connection.source_name, data);
}

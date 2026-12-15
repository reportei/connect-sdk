import { Connect } from "@reportei/connect";

const client = new Connect(); // reads REPORTEI_CONNECT_API_KEY

// The customer's token comes back only here: store it with the customer.
const { customer } = await client.customers.createCustomer({ name: "Padaria Central" });
const scoped = client.withCustomerToken(customer.api_token);

const { integration_session } = await scoped.customerIntegrations.createIntegrationSession({
  redirect_url: "https://your-app.com/connected",
});
console.log(integration_session.session_link);

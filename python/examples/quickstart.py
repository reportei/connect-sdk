from reportei_connect import Connect

client = Connect()  # reads REPORTEI_CONNECT_API_KEY

# The customer's token comes back only here: store it with the customer.
customer = client.customers.create_customer(name="Padaria Central")["customer"]
scoped = client.with_customer_token(customer["api_token"])

session = scoped.customer_integrations.create_integration_session(
    redirect_url="https://your-app.com/connected",
)["integration_session"]
print(session["session_link"])

package main

import (
	"context"
	"fmt"
	"log"

	connect "github.com/reportei/connect-sdk/go"
)

func main() {
	ctx := context.Background()
	client, err := connect.NewClient() // reads REPORTEI_CONNECT_API_KEY
	if err != nil {
		log.Fatal(err)
	}

	// The customer's token comes back only here: store it with the customer.
	created, err := client.Customers.CreateCustomer(ctx, &connect.CreateCustomerParams{Name: "Padaria Central"})
	if err != nil {
		log.Fatal(err)
	}
	scoped := client.WithCustomerToken(created.Customer.APIToken)

	session, err := scoped.CustomerIntegrations.CreateIntegrationSession(ctx, &connect.CreateIntegrationSessionParams{
		RedirectURL: connect.Ptr("https://your-app.com/connected"),
	})
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(session.IntegrationSession.SessionLink)
}

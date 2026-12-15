package main

import (
	"context"
	"fmt"
	"log"
	"os"

	connect "github.com/reportei/connect-sdk/go"
)

func main() {
	ctx := context.Background()
	client, err := connect.NewClient(connect.WithCustomerToken(os.Getenv("CUSTOMER_TOKEN")))
	if err != nil {
		log.Fatal(err)
	}

	active := connect.IntegrationStatusActive
	for connection, err := range client.CustomerIntegrations.ListCustomerIntegrationsAll(ctx, &connect.ListCustomerIntegrationsParams{Status: &active}) {
		if err != nil {
			log.Fatal(err)
		}
		result, err := client.Metrics.GetMetrics(ctx, &connect.GetMetricsParams{
			CustomerIntegration: connection.UUID,
			Start:               "2026-11-01",
			End:                 "2026-11-30",
			// Each metric needs its own uuid: its result comes back under that key.
			Metrics: []connect.MetricRequestItem{
				{ID: "f35a44ce-dac5-4188-aace-5c44a8952176", ReferenceKey: "ig:story_replies", Component: "number_v1", Metrics: []string{"replies"}},
			},
		})
		if err != nil {
			log.Fatal(err)
		}
		fmt.Println(connection.SourceName, result.Data)
	}
}

package main

import (
	"context"
	"errors"
	"fmt"
	"log"
	"time"

	connect "github.com/reportei/connect-sdk/go"
)

func main() {
	client, err := connect.NewClient(connect.WithMaxRetries(3), connect.WithTimeout(30*time.Second))
	if err != nil {
		log.Fatal(err)
	}

	_, err = client.Customers.CreateCustomer(context.Background(), &connect.CreateCustomerParams{Name: ""})
	var apiErr *connect.APIError
	switch {
	case errors.As(err, &apiErr) && apiErr.ErrorCode == "validation_error":
		fmt.Println(apiErr.Errors) // map[name:[...]]
	case errors.As(err, &apiErr) && apiErr.IsRateLimited():
		fmt.Printf("retry in %ds\n", apiErr.RetryAfter)
	case errors.As(err, &apiErr):
		fmt.Println(apiErr.StatusCode, apiErr.ErrorCode, apiErr.Message)
	case err != nil:
		log.Fatal(err)
	}
}

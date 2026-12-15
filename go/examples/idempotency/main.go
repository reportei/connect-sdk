package main

import (
	"context"
	"fmt"
	"log"
	"os"

	connect "github.com/reportei/connect-sdk/go"
)

func main() {
	client, err := connect.NewClient(connect.WithCustomerToken(os.Getenv("CUSTOMER_TOKEN")))
	if err != nil {
		log.Fatal(err)
	}

	var res connect.Response
	created, err := client.Posts.CreatePost(context.Background(), &connect.CreatePostParams{
		CustomerIntegration: connect.Ptr(os.Getenv("CONNECTION_UUID")),
		ExternalReference:   "campaign-42",
		Format:              "feed",
		Caption:             connect.Value("Novidades da semana"),
		Media:               []connect.CreatePostParamsMediaItem{{Type: "image", URL: "https://file.connect.reportei.com/m/photo.jpg"}},
	}, connect.WithIdempotencyKey("campaign-42-feed"), connect.WithResponseInto(&res))
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(created.Post.Status, res.IdempotentReplay)
}

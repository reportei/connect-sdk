package main

import (
	"errors"
	"io"
	"log"
	"net/http"
	"os"

	connect "github.com/reportei/connect-sdk/go"
)

func main() {
	http.HandleFunc("/webhooks/connect", func(w http.ResponseWriter, r *http.Request) {
		payload, err := io.ReadAll(r.Body)
		if err != nil {
			w.WriteHeader(http.StatusBadRequest)
			return
		}
		event, err := connect.VerifyWebhook(payload, r.Header.Get("Connect-Signature"), os.Getenv("CONNECT_WEBHOOK_SECRET"))
		var verr *connect.WebhookVerificationError
		if errors.As(err, &verr) {
			w.WriteHeader(http.StatusBadRequest)
			return
		}
		if event.Type == "post.published" {
			log.Println("published", event.Data.Object["uuid"])
		}
		w.WriteHeader(http.StatusNoContent)
	})
	log.Fatal(http.ListenAndServe(":3000", nil))
}

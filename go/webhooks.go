package connect

import (
	"crypto/hmac"
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"strconv"
	"strings"
	"time"
)

type verifyConfig struct {
	tolerance time.Duration
	now       time.Time
}

// VerifyOption adjusts VerifyWebhook.
type VerifyOption func(*verifyConfig)

// WithTolerance sets how far the signature's timestamp may be from now. Defaults to 5 minutes.
func WithTolerance(d time.Duration) VerifyOption { return func(c *verifyConfig) { c.tolerance = d } }

// WithNow replaces the current time, for tests.
func WithNow(t time.Time) VerifyOption { return func(c *verifyConfig) { c.now = t } }

// VerifyWebhook checks the Connect-Signature header of a delivery and returns the parsed
// event. payload must be the raw body as received: re-encoding the JSON changes the bytes
// and the signature no longer matches. It returns a *WebhookVerificationError when no v1
// signature matches the secret or the timestamp is outside the tolerance.
func VerifyWebhook(payload []byte, signatureHeader, secret string, opts ...VerifyOption) (*WebhookEvent, error) {
	cfg := verifyConfig{tolerance: 5 * time.Minute, now: time.Now()}
	for _, opt := range opts {
		opt(&cfg)
	}
	if signatureHeader == "" {
		return nil, &WebhookVerificationError{Reason: "missing Connect-Signature header"}
	}
	if secret == "" {
		return nil, &WebhookVerificationError{Reason: "missing webhook secret"}
	}

	var timestamp int64
	hasTimestamp := false
	var signatures []string
	for _, part := range strings.Split(signatureHeader, ",") {
		key, value, _ := strings.Cut(strings.TrimSpace(part), "=")
		switch key {
		case "t":
			t, err := strconv.ParseInt(value, 10, 64)
			if err == nil {
				timestamp, hasTimestamp = t, true
			}
		case "v1":
			if value != "" {
				signatures = append(signatures, value)
			}
		}
	}
	if !hasTimestamp {
		return nil, &WebhookVerificationError{Reason: "Connect-Signature has no valid timestamp"}
	}
	if len(signatures) == 0 {
		return nil, &WebhookVerificationError{Reason: "Connect-Signature has no v1 signature"}
	}
	if diff := cfg.now.Sub(time.Unix(timestamp, 0)); diff > cfg.tolerance || -diff > cfg.tolerance {
		return nil, &WebhookVerificationError{Reason: "Connect-Signature timestamp is outside the tolerance"}
	}

	mac := hmac.New(sha256.New, []byte(secret))
	mac.Write([]byte(strconv.FormatInt(timestamp, 10) + "."))
	mac.Write(payload)
	expected := []byte(hex.EncodeToString(mac.Sum(nil)))
	matched := false
	for _, sig := range signatures {
		if hmac.Equal([]byte(sig), expected) {
			matched = true
		}
	}
	if !matched {
		return nil, &WebhookVerificationError{Reason: "no signature in Connect-Signature matches the payload"}
	}

	var event WebhookEvent
	if err := json.Unmarshal(payload, &event); err != nil {
		return nil, &WebhookVerificationError{Reason: "the payload is not valid JSON"}
	}
	return &event, nil
}

// Verify is VerifyWebhook, beside the endpoint operations.
func (s *WebhooksService) Verify(payload []byte, signatureHeader, secret string, opts ...VerifyOption) (*WebhookEvent, error) {
	return VerifyWebhook(payload, signatureHeader, secret, opts...)
}

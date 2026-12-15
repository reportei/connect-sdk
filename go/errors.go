package connect

import (
	"encoding/json"
	"fmt"
	"net/http"
	"strconv"
)

// APIError is returned when the API answers with a status outside 2xx. Branch on
// StatusCode and ErrorCode, never on Message:
//
//	var apiErr *connect.APIError
//	if errors.As(err, &apiErr) && apiErr.ErrorCode == "validation_error" { ... }
//
// Connect answers 403, not 404, for a resource that doesn't exist or belongs to another merchant.
type APIError struct {
	StatusCode int
	// ErrorCode is the stable identifier of the refusal.
	ErrorCode string
	Message   string
	// Errors holds the per-field messages of a validation error.
	Errors map[string][]string
	// RetryAfter, Window and Limit are set on a 429.
	RetryAfter int
	Window     string
	Limit      int
	Body       []byte
	Header     http.Header
}

func (e *APIError) Error() string {
	if e.ErrorCode != "" {
		return fmt.Sprintf("connect: %d %s: %s", e.StatusCode, e.ErrorCode, e.Message)
	}
	return fmt.Sprintf("connect: %d: %s", e.StatusCode, e.Message)
}

// IsRateLimited reports whether the error is a 429.
func (e *APIError) IsRateLimited() bool { return e.StatusCode == http.StatusTooManyRequests }

// ConnectionError is returned when a request never got an answer.
type ConnectionError struct {
	Err error
	// Timeout is true when the attempt exceeded WithTimeout.
	Timeout bool
}

func (e *ConnectionError) Error() string {
	if e.Timeout {
		return "connect: request timed out: " + e.Err.Error()
	}
	return "connect: could not reach the API: " + e.Err.Error()
}

func (e *ConnectionError) Unwrap() error { return e.Err }

// WebhookVerificationError is returned by VerifyWebhook.
type WebhookVerificationError struct{ Reason string }

func (e *WebhookVerificationError) Error() string {
	return "connect: webhook verification failed: " + e.Reason
}

func newAPIError(status int, body []byte, header http.Header) *APIError {
	e := &APIError{StatusCode: status, Body: body, Header: header}
	var parsed struct {
		Message    *string             `json:"message"`
		ErrorCode  *string             `json:"error_code"`
		Errors     map[string][]string `json:"errors"`
		RetryAfter *int                `json:"retry_after"`
		Window     *string             `json:"window"`
		Limit      *int                `json:"limit"`
		Error      *struct {
			Message string `json:"message"`
			Code    string `json:"code"`
		} `json:"error"`
	}
	if json.Unmarshal(body, &parsed) == nil {
		if parsed.Message != nil {
			e.Message = *parsed.Message
		}
		if parsed.ErrorCode != nil {
			e.ErrorCode = *parsed.ErrorCode
		}
		// The LLM routes answer in the OpenAI format: {"error": {"message", "code"}}.
		if parsed.Error != nil {
			if e.Message == "" {
				e.Message = parsed.Error.Message
			}
			if e.ErrorCode == "" {
				e.ErrorCode = parsed.Error.Code
			}
		}
		e.Errors = parsed.Errors
		if parsed.RetryAfter != nil {
			e.RetryAfter = *parsed.RetryAfter
		}
		if parsed.Window != nil {
			e.Window = *parsed.Window
		}
		if parsed.Limit != nil {
			e.Limit = *parsed.Limit
		}
	} else if len(body) > 0 {
		e.Message = string(body[:min(len(body), 500)])
	}
	if e.RetryAfter == 0 && status == http.StatusTooManyRequests {
		if s, err := strconv.Atoi(header.Get("Retry-After")); err == nil {
			e.RetryAfter = s
		}
	}
	if e.Message == "" {
		e.Message = http.StatusText(status)
	}
	return e
}

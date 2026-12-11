package connect

import (
	"bytes"
	"encoding/json"
)

// Nullable is an optional request field that the API also accepts as null, usually to clear a
// value. Leave the field nil to omit it, set it with Value to send a value, or with Null to send
// null.
type Nullable[T any] struct {
	value T
	null  bool
}

// Value sends v in a Nullable field.
func Value[T any](v T) *Nullable[T] { return &Nullable[T]{value: v} }

// Null sends null in a Nullable field.
func Null[T any]() *Nullable[T] { return &Nullable[T]{null: true} }

// Get returns the value and whether it is set, false meaning null.
func (n Nullable[T]) Get() (T, bool) { return n.value, !n.null }

func (n Nullable[T]) MarshalJSON() ([]byte, error) {
	if n.null {
		return []byte("null"), nil
	}
	return json.Marshal(n.value)
}

func (n *Nullable[T]) UnmarshalJSON(data []byte) error {
	if bytes.Equal(bytes.TrimSpace(data), []byte("null")) {
		*n = Nullable[T]{null: true}
		return nil
	}
	*n = Nullable[T]{}
	return json.Unmarshal(data, &n.value)
}

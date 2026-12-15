package connect

import (
	"context"
	"encoding/json"
	"iter"
	"net/url"
	"strconv"
)

type pagination struct {
	style string // "page" or "cursor"
	param string
	items string
	next  []string
}

// paginate walks every page of a list. Page lists stop when links.next is empty (Ads) or
// meta.current_page reaches meta.last_page; cursor lists stop when the cursor is empty.
func paginate[T any](ctx context.Context, c *Client, op *operation, pathParams map[string]string, params any, p pagination, opts []Option) iter.Seq2[T, error] {
	return func(yield func(T, error) bool) {
		page := startPage(params)
		cursor := ""
		if p.style == "cursor" {
			cursor = startCursor(params, p.param)
		}
		for {
			extra := url.Values{}
			if p.style == "page" {
				extra.Set("page", strconv.Itoa(page))
			} else if cursor != "" {
				extra.Set(p.param, cursor)
			}

			var raw map[string]json.RawMessage
			if err := c.do(ctx, op, pathParams, params, nil, extra, &raw, opts); err != nil {
				var zero T
				yield(zero, err)
				return
			}

			key := "data"
			if p.style == "cursor" {
				key = p.items
			}
			var items []T
			if data, ok := raw[key]; ok {
				if err := json.Unmarshal(data, &items); err != nil {
					var zero T
					yield(zero, err)
					return
				}
			}
			for _, item := range items {
				if !yield(item, nil) {
					return
				}
			}
			if len(items) == 0 {
				return
			}

			if p.style == "page" {
				if !hasNextPage(raw) {
					return
				}
				page++
				continue
			}
			next := nextCursor(raw, p.next)
			if next == "" || next == cursor {
				return
			}
			cursor = next
		}
	}
}

func hasNextPage(raw map[string]json.RawMessage) bool {
	if links, ok := raw["links"]; ok {
		var l struct {
			Next *string `json:"next"`
		}
		if json.Unmarshal(links, &l) == nil {
			return l.Next != nil && *l.Next != ""
		}
	}
	var meta struct {
		CurrentPage *int `json:"current_page"`
		LastPage    *int `json:"last_page"`
	}
	if m, ok := raw["meta"]; ok && json.Unmarshal(m, &meta) == nil && meta.CurrentPage != nil && meta.LastPage != nil {
		return *meta.CurrentPage < *meta.LastPage
	}
	return false
}

func nextCursor(raw map[string]json.RawMessage, path []string) string {
	current := raw
	for i, key := range path {
		value, ok := current[key]
		if !ok {
			return ""
		}
		if i == len(path)-1 {
			var s *string
			if json.Unmarshal(value, &s) != nil || s == nil {
				return ""
			}
			return *s
		}
		current = nil
		if json.Unmarshal(value, &current) != nil {
			return ""
		}
	}
	return ""
}

func startPage(params any) int {
	q := url.Values{}
	_ = encodeQuery(params, q)
	if n, err := strconv.Atoi(q.Get("page")); err == nil && n > 0 {
		return n
	}
	return 1
}

func startCursor(params any, name string) string {
	q := url.Values{}
	_ = encodeQuery(params, q)
	return q.Get(name)
}

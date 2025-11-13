package main

import (
	"bytes"
	"compress/gzip"
	_ "embed"
	"encoding/json"
	"fmt"
)

// gzipped JSON data containing the timezone mappings
//
// from `/tz/timezones.json`
//
//go:embed timezones.json.gz
var compressedData []byte

var timezones map[string]string

func init() {
	reader, err := gzip.NewReader(bytes.NewReader(compressedData))
	if err != nil {
		panic(fmt.Errorf("failed to create gzip reader: %w", err))
	}
	defer reader.Close()

	decoder := json.NewDecoder(reader)
	if err := decoder.Decode(&timezones); err != nil {
		panic(fmt.Errorf("failed to decode JSON data: %w", err))
	}
}

// GetTimezone retrieves the VTIMEZONE data for a given timezone ID.
//
//Example:
/*
	tzid := "America/New_York"
	data, exists := GetTimezone(tzid)
	if exists {
		fmt.Println("VTIMEZONE data:", data)
	} else {
		fmt.Println("Timezone not found")
	}
*/
func GetTimezone(tzid string) (string, bool) {
	data, exists := timezones[tzid]
	if !exists {
		return "", false
	}

	return data, exists
}

func main() {
	tzid := "America/New_York"
	data, exists := GetTimezone(tzid)
	if exists {
		fmt.Println("VTIMEZONE data:\n\n", data)
	} else {
		fmt.Println("Timezone not found")
	}
}

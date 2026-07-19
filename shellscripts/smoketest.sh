#!/bin/bash

URL="https://example.com"

STATUS=$(curl -o /dev/null -s -w "%{http_code}" "$URL")

if [ "$STATUS" -eq 200 ]; then
    echo "Smoke Test Passed"
    exit 0
else
    echo "Smoke Test Failed"
    exit 1
fi
#!/bin/bash

URL="https://example.com"

TOTAL=100

SUCCESS=0

for ((i=1;i<=TOTAL;i++))
do
    STATUS=$(curl -o /dev/null -s -w "%{http_code}" "$URL")

    if [ "$STATUS" -eq 200 ]
    then
        SUCCESS=$((SUCCESS+1))
    fi
done

echo "Total Requests : $TOTAL"
echo "Successful     : $SUCCESS"
echo "Failed         : $((TOTAL-SUCCESS))"
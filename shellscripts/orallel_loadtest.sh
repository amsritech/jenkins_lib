#!/bin/bash

URL="https://example.com"

REQUESTS=200

for ((i=1;i<=REQUESTS;i++))
do
(
curl -o /dev/null -s "$URL"
echo "Completed $i"
) &
done

wait

echo "Load Test Finished"
#!/bin/bash

ORIGINAL_FILE="example.txt"
RENAMED_FILE="renamed_example.txt"
echo "**********************"
touch "$ORIGINAL_FILE"
echo "the file '$ORIGINAL_FILE' created"

mv "$ORIGINAL_FILE" "$RENAMED_FILE"
echo "the file renamed to-'$RENAMED_FILE'."
echo "**********************"


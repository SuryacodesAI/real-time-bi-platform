#!/bin/bash

echo "Resetting pipeline..."

echo "Clearing processed data"
rm -rf data/processed/*

echo "Clearing logs"
rm -rf monitoring/logs/*

echo "Reset complete"
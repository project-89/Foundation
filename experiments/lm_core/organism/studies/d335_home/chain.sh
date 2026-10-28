#!/bin/bash
# d335 then, if its rule chose an arm, d336 (DESIGN 11.114).
cd "$(dirname "$0")"
./run_d335.sh > d335.log 2>&1
./run_d336.sh > d336.log 2>&1

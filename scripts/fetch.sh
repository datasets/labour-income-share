#!/bin/sh
# Download ILO modelled estimates of the labour income share (LAP_2GDP_NOC_RT_A) and area names from the ILOSTAT API
# into archive/raw/ (not committed).
set -eu
cd "$(dirname "$0")/.."
mkdir -p archive/raw
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
curl -sSf -A "$UA" -o archive/raw/lap.csv "https://rplumber.ilo.org/data/indicator/?id=LAP_2GDP_NOC_RT_A&format=.csv"
curl -sSf -A "$UA" -o archive/raw/areas.csv "https://rplumber.ilo.org/metadata/dic/?var=ref_area&format=.csv&lang=en"

# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections
r=list(csv.DictReader(open('data/labour-income-share.csv')))
g=lambda a,y: next(x['labour_income_share_pct'] for x in r if x['ref_area']==a and x['year']==y)
for a in ('X01','USA','DEU','FRA','X05','X02'): print(a, g(a,'2004'), g(a,'2024'))
print(collections.Counter(x['status'] for x in r if x['year']=='2024' and x['kind']=='country'), len(r), len({x['ref_area'] for x in r if x['kind']=='country'}), len({x['ref_area'] for x in r if x['kind']=='aggregate'}))
PY
```

Expected: World 54.0 -> 52.5; USA 62.01 -> 55.45 (2024 imputed); Germany 62.0 -> 62.0; France 60.0 -> 60.0; high income 57.4 -> 54.3; low income 38.2 (2024). 2024 country statuses: national 26, imputed 91, extrapolated 67. 6,329 rows; 189 countries; 87 aggregates.

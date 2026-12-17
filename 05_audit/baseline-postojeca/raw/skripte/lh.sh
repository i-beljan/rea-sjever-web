#!/bin/bash
R=/home/claude/rea-sjever-web/05_audit/baseline-postojeca/raw
node -e 'for(const [n,u] of require("/tmp/a5/pages.json"))console.log(n,u)' | while read n u; do
 for i in 1 2 3; do
  npx lighthouse "$u" --chrome-flags="--headless=new --no-sandbox --proxy-server=http://127.0.0.1:41687" --form-factor=mobile --only-categories=performance,accessibility,best-practices,seo --output=json --output-path=$R/lighthouse-$n-run$i.json --quiet >/dev/null 2>&1
  echo "$n $i done $(date +%T)" >> /tmp/a5/lh.log
 done
done
echo ALLDONE >> /tmp/a5/lh.log

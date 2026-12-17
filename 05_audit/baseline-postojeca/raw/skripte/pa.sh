R=/home/claude/rea-sjever-web/05_audit/baseline-postojeca/raw
cat > /tmp/a5/pa.json <<J
{"chromeLaunchConfig":{"executablePath":"/usr/bin/google-chrome","args":["--no-sandbox","--proxy-server=http://127.0.0.1:41687"]},"standard":"WCAG2AA","timeout":60000,"wait":2000}
J
node -e 'for(const [n,u] of require("/tmp/a5/pages.json"))console.log(n,u)' | while read n u; do
 npx pa11y --config /tmp/a5/pa.json --reporter json "$u" > $R/pa11y-$n.json 2>/tmp/a5/pa-$n.err; echo $n $(node -e "try{const j=require('$R/pa11y-$n.json');console.log(j.length)}catch(e){console.log('ERR')}")
done

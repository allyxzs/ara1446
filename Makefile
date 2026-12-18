.PHONY: build test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1446 demo
grafico:
	./bin/ara1446 grafico assets/grafico.svg
serve:
	./bin/ara1446 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1446 grafico /tmp/ara1446-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1446-grafico-check.svg
	./bin/ara1446 demo > /dev/null
	./bin/ara1446 compare exemplo/planets.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +

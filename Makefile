.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m py_compile src/cidades_historicas/*.py
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1386 demo
grafico:
	./bin/ara1386 grafico assets/grafico.svg
serve:
	./bin/ara1386 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1386 grafico .grafico-check.svg
	diff assets/grafico.svg .grafico-check.svg
	rm -f .grafico-check.svg
	./bin/ara1386 demo > /dev/null
	./bin/ara1386 roteiro exemplo/cidade.json > /dev/null
	./bin/ara1386 --version
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
	rm -f .grafico-check.svg

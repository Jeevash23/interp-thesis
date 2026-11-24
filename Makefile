.PHONY: thesis check clean

# Build thesis.pdf from latex/ (needs a TeX distribution with latexmk)
thesis:
	cd latex && latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=../build -jobname=thesis main.tex
	cp build/thesis.pdf thesis.pdf

# Check the numbers in README.md against thesis.pdf. Pass the eighth paper's PDF to check finding 8 too:
#   make check PAPER8=path/to/jeevash-2026-skill-updates.pdf
check:
	python3 tools/check_numbers.py $(PAPER8)

clean:
	rm -rf build

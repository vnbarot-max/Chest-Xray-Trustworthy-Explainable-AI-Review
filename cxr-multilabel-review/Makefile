PY ?= python3

.PHONY: all paper figs clean

all: paper

paper:
	$(PY) src/build.py
	soffice --headless --convert-to pdf --outdir paper paper/Multi-Label_CXR_Review.docx

figs:
	$(PY) figs/generate_figures.py

clean:
	rm -rf src/__pycache__ pdfout prev paper/*.pdf

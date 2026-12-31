PYTHON ?= python3
SOURCE_DATE_EPOCH ?= 1797724800
FORCE_SOURCE_DATE ?= 1
export SOURCE_DATE_EPOCH FORCE_SOURCE_DATE
PDFLATEX ?= pdflatex -interaction=nonstopmode -halt-on-error
BIBTEX ?= bibtex

FIGS := figures/fig1_living_gravity_ladder.pdf \
        figures/fig2_active_cloaking_spin2_monopole.pdf \
        figures/fig3_free_surfing_recoil_calorimetry.pdf

.PHONY: all figures pdf clean distclean

all: pdf

figures: $(FIGS)

$(FIGS): generate_figures_07h.py data/cb_paper07f_snapshot.json
	$(PYTHON) generate_figures_07h.py --snapshot data/cb_paper07f_snapshot.json --out-dir figures

pdf: main.pdf

main.pdf: main.tex references.bib $(FIGS)
	$(PDFLATEX) main.tex
	$(BIBTEX) main
	$(PDFLATEX) main.tex
	$(PDFLATEX) main.tex

clean:
	rm -f main.aux main.bbl main.blg main.log main.out main.toc

distclean: clean
	rm -f main.pdf

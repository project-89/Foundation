PYTHON ?= python3
SOURCE_DATE_EPOCH ?= 1797984000
FORCE_SOURCE_DATE ?= 1
export SOURCE_DATE_EPOCH FORCE_SOURCE_DATE
PDFLATEX ?= pdflatex -interaction=nonstopmode -halt-on-error
BIBTEX ?= bibtex

FIGS := figures/fig1_frontier_living_vs_frozen.pdf \
        figures/fig2_fluidized_spin2_and_tension.pdf \
        figures/fig3_energy_budget_and_bench_v4.pdf

CB_RCPT := ../../experiments/coherence_bridge/receipts
HW_RCPT := ../../experiments/coherence_bridge/bench_v4/hardware/v4_0/receipts
DEPS := generate_figures_07i.py \
        $(CB_RCPT)/cb-012a/summary.json \
        $(wildcard $(CB_RCPT)/cb-012a/blocks/block_*.json) \
        $(CB_RCPT)/cb-012b/summary.json \
        $(CB_RCPT)/cb-013b/summary.json \
        $(CB_RCPT)/cb-014/summary.json \
        $(CB_RCPT)/cb-014b/summary.json \
        $(CB_RCPT)/cb-014b/stage99.json \
        $(CB_RCPT)/cb-015/summary.json \
        $(CB_RCPT)/cb-015/stage99.json \
        $(CB_RCPT)/cb-016/summary.json \
        $(CB_RCPT)/cb-016/stage99_deterministic.json \
        $(wildcard $(CB_RCPT)/cb-016/block_*.json) \
        $(HW_RCPT)/electronics_verification_v4.json \
        $(HW_RCPT)/ngspice_analog_bond_v4.json

.PHONY: all figures pdf clean distclean

all: pdf

figures: $(FIGS)

$(FIGS): $(DEPS)
	$(PYTHON) generate_figures_07i.py --out-dir figures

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

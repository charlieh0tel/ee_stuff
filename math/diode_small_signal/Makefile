DOCS = diode_smallsignal diode_reactive diode_not_squarelaw_newsletter diode_not_squarelaw_qex
PDFS = $(DOCS:=.pdf) diode_not_squarelaw_newsletter_bw.pdf

COMPILER = pdflatex
FLAGS = -interaction=nonstopmode -halt-on-error

all: $(PDFS)

regimes_figure.pdf: make_regimes_figure.py
	./make_regimes_figure.py

regimes_figure_newsletter.pdf: make_regimes_figure.py
	./make_regimes_figure.py --newsletter

regimes_figure_newsletter_bw.pdf: make_regimes_figure.py
	./make_regimes_figure.py --newsletter --bw

diode_smallsignal.pdf: diode_smallsignal.tex regimes_figure.pdf
	$(COMPILER) $(FLAGS) diode_smallsignal.tex
	$(COMPILER) $(FLAGS) diode_smallsignal.tex

diode_reactive.pdf: diode_reactive.tex
	$(COMPILER) $(FLAGS) diode_reactive.tex
	$(COMPILER) $(FLAGS) diode_reactive.tex

diode_not_squarelaw_newsletter.pdf: diode_not_squarelaw_newsletter.tex regimes_figure_newsletter.pdf
	$(COMPILER) $(FLAGS) diode_not_squarelaw_newsletter.tex
	$(COMPILER) $(FLAGS) diode_not_squarelaw_newsletter.tex

diode_not_squarelaw_newsletter_bw.pdf: diode_not_squarelaw_newsletter.tex regimes_figure_newsletter_bw.pdf
	$(COMPILER) $(FLAGS) -jobname=diode_not_squarelaw_newsletter_bw "\def\BWPRINT{1}\input{diode_not_squarelaw_newsletter.tex}"
	$(COMPILER) $(FLAGS) -jobname=diode_not_squarelaw_newsletter_bw "\def\BWPRINT{1}\input{diode_not_squarelaw_newsletter.tex}"

diode_not_squarelaw_qex.pdf: diode_not_squarelaw_qex.tex regimes_figure.pdf
	$(COMPILER) $(FLAGS) diode_not_squarelaw_qex.tex
	$(COMPILER) $(FLAGS) diode_not_squarelaw_qex.tex

lint: make_regimes_figure.py
	uvx ruff check make_regimes_figure.py
	uvx ruff format --check make_regimes_figure.py

format: make_regimes_figure.py
	uvx ruff format make_regimes_figure.py

clean:
	rm -f *.aux *.log *.out *.fls *.fdb_latexmk *.synctex.gz

cleanall: clean
	rm -f $(PDFS) regimes_figure.pdf regimes_figure_newsletter.pdf regimes_figure_newsletter_bw.pdf

.PHONY: all lint format clean cleanall

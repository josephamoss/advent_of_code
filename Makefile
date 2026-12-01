
YEAR ?= 2026

day-%:
	poetry run python -m aoc_$(YEAR).day_$*.main $(ARGS)
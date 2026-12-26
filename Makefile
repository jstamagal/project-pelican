.PHONY: test
test:
	@python3 -B -m unittest discover -s tests
	@python3 -B tests/check_repeats.py

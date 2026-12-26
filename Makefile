.PHONY: test run-check
test:
	@python3 -B -m unittest discover -s tests
	@python3 -B tests/check_repeats.py

# Before committing a refresh: were the right number of lines retired and added?
run-check:
	@python3 -B tests/check_run.py

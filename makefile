YEAR ?= 2026
PYTHON = .venv/bin/python
SCRIPT = $(YEAR)/day$(DAY).py
INPUTS = $(YEAR)/data/day$(DAY)

ifndef DAY
$(error DAY is not set, e.g. make watch DAY=4)
endif

.PHONY: new watch
new: $(SCRIPT)

# No prerequisites on purpose: an existing solution is never overwritten
$(SCRIPT):
	mkdir -p $(INPUTS)
	touch $(INPUTS)/input.txt $(INPUTS)/test.txt $(INPUTS)/test2.txt
	cp template.py $@

watch: new
	ls $(SCRIPT) $(INPUTS)/*.txt | entr -c -r $(PYTHON) $(SCRIPT)

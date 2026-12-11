CC       := gcc
CFLAGS   := -Wall -Wextra -std=c11
BINDIR   := bin
SRCDIR   := src

TARGETS := $(BINDIR)/type1 \
           $(BINDIR)/type2 \
           $(BINDIR)/type3 \
           $(BINDIR)/type4 \
           $(BINDIR)/lab5_overview \
           $(BINDIR)/process_approach \
           $(BINDIR)/process_approach_checked \
           $(BINDIR)/fork_exit_codes \
           $(BINDIR)/fork_staggered

.PHONY: all run check_order clean

all: $(BINDIR) $(TARGETS)

$(BINDIR):
	mkdir -p $(BINDIR)

$(BINDIR)/%: $(SRCDIR)/%.c | $(BINDIR)
	$(CC) $(CFLAGS) $< -o $@

run: all
	@for t in $(TARGETS); do \
		echo "=== $$t ==="; \
		./$$t; \
	done

check_order: $(BINDIR)/process_approach
	@for i in $$(seq 1 10); do \
		echo "--- Run $$i ---"; \
		./$(BINDIR)/process_approach; \
	done

clean:
	rm -rf $(BINDIR)

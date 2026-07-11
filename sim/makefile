RTL_DIR      := rtl
TB_DIR       := tb
SIM_DIR      := sim
LOG_DIR      := logs
CFG_DIR      := config
SCRIPT_DIR   := scripts

LIB          := work
TOP          := counter_tb
SNAPSHOT     := counter_opt

RTL_FILES    := ../$(RTL_DIR)/counter.sv
TB_FILES     := ../$(TB_DIR)/counter_tb.sv

TESTNAME ?= smoke_test
SEED     ?= random
DEFINES  ?=

VLOG_FLAGS = -sv \
             $(addprefix +define+,$(DEFINES)) \
             +acc

.PHONY: lib compile opt run runc regress clean

lib:
	@mkdir -p $(LOG_DIR)
	vlib $(LIB)

compile: lib
	vlog $(VLOG_FLAGS) \
	     $(RTL_FILES) \
	     $(TB_FILES) \
	     -l $(LOG_DIR)/compile.log

opt: compile
	vopt $(TOP) -o $(SNAPSHOT)

run: opt
	vsim \
		$(SNAPSHOT) \
		+TESTNAME=$(t) \
		+SEED=$(seed) \
		-l $(LOG_DIR)/$(t)_$(seed).log \
		-do "do $(SIM_DIR)/run.do"

runc: opt
	vsim -c \
		$(SNAPSHOT) \
		+TESTNAME=$(TESTNAME) \
		+SEED=$(SEED) \
		-do "run -all; quit -f" \
		-l $(LOG_DIR)/$(t)_$(seed).log

regress:
	python3 $(SCRIPT_DIR)/run_regression.py \
	        $(CFG_DIR)/test_config.yaml

clean:
	rm -rf work
	rm -rf logs
	rm -f transcript
	rm -f vsim.wlf
	rm -f *.jou
	rm -f *.log
#-------------------------------------------------------------
# wave.do
#-------------------------------------------------------------

quietly WaveActivateNextPane {} 0

# Inputs
add wave sim:/counter_tb/dut/clk
add wave sim:/counter_tb/dut/rst_n
add wave sim:/counter_tb/dut/en

# Outputs
add wave sim:/counter_tb/dut/count

# Divider
add wave -divider Testbench

add wave sim:/counter_tb/start
add wave sim:/counter_tb/done

configure wave -namecolwidth 200
configure wave -valuecolwidth 80
configure wave -justifyvalue left
configure wave -signalnamewidth 1
configure wave -timelineunits ns

update
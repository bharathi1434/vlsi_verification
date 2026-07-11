#-------------------------------------------------------------
# run.do
# Executed automatically by "make run"
#-------------------------------------------------------------

transcript on

# Display simulation time
echo "=========================================="
echo "Simulation Started"
echo "=========================================="

# Source waveform configuration
do wave.do

# Run simulation
run -all

echo "=========================================="
echo "Simulation Finished"
echo "=========================================="
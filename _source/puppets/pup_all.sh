export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd work/pop
../venv/bin/python pup_cast.py all > pup_all.log 2>&1
echo done >> pup_all.log

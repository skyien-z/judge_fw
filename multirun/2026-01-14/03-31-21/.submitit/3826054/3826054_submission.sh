#!/bin/bash

# Parameters
#SBATCH --constraint=gpu80
#SBATCH --error=/scratch/gpfs/HENDERSON/kz9921/policy_judge_fw/multirun/2026-01-14/03-31-21/.submitit/%j/%j_0_log.err
#SBATCH --gres=gpu:4
#SBATCH --job-name=run_judges
#SBATCH --mem=120GB
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --open-mode=append
#SBATCH --output=/scratch/gpfs/HENDERSON/kz9921/policy_judge_fw/multirun/2026-01-14/03-31-21/.submitit/%j/%j_0_log.out
#SBATCH --partition=pli-c
#SBATCH --signal=USR2@120
#SBATCH --time=60
#SBATCH --wckey=submitit

# setup
export HYDRA_FULL_ERROR=1
module purge
module load anaconda3/2024.6
conda activate vllm_env

# command
export SUBMITIT_EXECUTOR=slurm
srun --unbuffered --output /scratch/gpfs/HENDERSON/kz9921/policy_judge_fw/multirun/2026-01-14/03-31-21/.submitit/%j/%j_%t_log.out --error /scratch/gpfs/HENDERSON/kz9921/policy_judge_fw/multirun/2026-01-14/03-31-21/.submitit/%j/%j_%t_log.err /home/kz9921/.conda/envs/judge_fw/bin/python -u -m submitit.core._submit /scratch/gpfs/HENDERSON/kz9921/policy_judge_fw/multirun/2026-01-14/03-31-21/.submitit/%j

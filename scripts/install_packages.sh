# Uncomment if dependencies are missing
python3 -m venv bike_env
source bike_env/bin/activate
python3 -m ensurepip --upgrade
python3 -m pip install pandas
python3 -m pip install lifelines scikit-learn seaborn
python3 -m pip install plotly
python3 -m pip install nbformat
# install ipykernel for jupyter
python3 -m pip install ipykernel

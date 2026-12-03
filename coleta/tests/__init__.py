import os
from pathlib import Path

os.environ["COLETA_CONFIG"] = str(Path(__file__).with_name("coleta-teste.yml"))

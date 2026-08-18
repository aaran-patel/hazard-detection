13-8-26 Beginning work on Hazard Training Models
13-8-26  wheelbarrow class integrated (273 train / 78 val images from Roboflow Univers
18-8-26 Wheelbarrow integrated (273/78 train/val). Fork,
  Hoe, Rake, Water can reinforced with 114/38 additional train/val
  images from garden-handy-tools dataset. Farmbot, Grass sheer, Hose,
  Sickle still have no dedicated data beyond best.pt's original
  training. Next: retrain and check per-class mAP across all 10
  classes, not just Wheelbarrow.
## Setup
<br>python3 -m venv ~/venvs/hazard-detect<br>
<br>source ~/venvs/hazard-detect/bin/activate<br>
<br>pip install -r requirements.txt<br>

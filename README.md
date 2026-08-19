13-8-26 Beginning work on Hazard Training Models

13-8-26  wheelbarrow class integrated (273 train / 78 val images from Roboflow Univers

18-8-26 Wheelbarrow integrated (273/78 train/val). Fork,
  Hoe, Rake, Water can reinforced with 114/38 additional train/val
  images from garden-handy-tools dataset. Farmbot, Grass sheer, Hose,
  Sickle still have no dedicated data beyond best.pt's original
  training. Next: retrain and check per-class mAP across all 10
  classes, not just Wheelbarrow.

19-8-26 
Results (final validation, patience40 run)
| Class        | mAP50 | Recall | Notes                          |
|--------------|-------|--------|---------------------------------|
| Fork         | 0.991 | 0.958  | Strong, well-supported          |
| Grass shear  | 0.995 | 1.00   | Only 3 val instances, low confidence |
| Hoe          | 0.995 | 0.991  | Strong, well-supported          |
| Hose         | 0.995 | 1.00   | Only 3 val instances, low confidence |
| Rake         | 0.995 | 0.990  | Strong, well-supported          |
| Shovel       | 0.995 | 1.00   | Strong                          |
| Sickle       | 0.995 | 1.00   | Only 4 val instances, low confidence |
| Water can    | 0.991 | 0.973  | Strong, well-supported          |
| Wheelbarrow  | 0.642 | 0.556  | Strong, wll-supported           |
| Farmbot      | —     | —      | No data available, untested     |

This repo fine-tunes Liam McKenna's original 9-class greenhouse hazard
detector (Farmbot, Fork, Grass shear, Hoe, Hose, Rake, Shovel, Sickle,
Water can) to also recognize Wheelbarrow, using AABB object detection.
Training data was sourced entirely from public Roboflow Universe
datasets rather than self-collected photos, filtered and remapped to
match this project's class indices, with polygon-format annotations
 converted to bounding boxes where needed. Seven datasets were
evaluated in total; several were skipped or scoped down deliberately.
Validation was iterative and revealed real lessons along
the way. Fork, Hoe, Rake, Shovel and Water can are strongly validated. Wheelbarrow remains
the primary open weakness. Farmbot has no available public data and
is entirely untested by this project, inherited as-is from the
original best.pt.

## Setup
<br>python3 -m venv ~/venvs/hazard-detect<br>
<br>source ~/venvs/hazard-detect/bin/activate<br>
<br>pip install -r requirements.txt<br>

## Using this model
The final trained weights are committed at `models/final/best.pt`.
Load with: `from ultralytics import YOLO; model = YOLO("models/final/best.pt")`


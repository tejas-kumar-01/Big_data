"""
Root Streamlit Entrypoint.
Delegates to traffic_accident_analysis/app.py.
"""
import os
import sys

base_dir = os.path.dirname(os.path.abspath(__file__))
project_dir = os.path.join(base_dir, "traffic_accident_analysis")

for p in [project_dir, base_dir]:
    if p not in sys.path:
        sys.path.insert(0, p)

# Execute the main dashboard file
sub_app = os.path.join(project_dir, "app.py")
with open(sub_app, "r", encoding="utf-8") as f:
    code = compile(f.read(), sub_app, 'exec')
    exec(code, {**globals(), "__file__": sub_app})

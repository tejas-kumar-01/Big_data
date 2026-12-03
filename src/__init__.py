import os
import sys

# Ensure traffic_accident_analysis is on path
_base = os.path.dirname(os.path.abspath(__file__))
_parent = os.path.dirname(_base)
_sub = os.path.join(_parent, "traffic_accident_analysis")
for _p in [_sub, _parent]:
    if _p not in sys.path:
        sys.path.insert(0, _p)

from traffic_accident_analysis.src import *

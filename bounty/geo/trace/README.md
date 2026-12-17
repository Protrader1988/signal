# Map tracing (Dec 17, 2026)
Tools that trace an adopted zoning map onto NJOGIS parcels. Inputs are the map files in bounty/inbox; outputs are
bounty/snapshot/<town>/traced_zoning.csv (district per parcel, sampled share, overlay marks).
- Edgewater (vector, 4 sheets): ew_trace.py (block-label similarity fit, scale prior 1"=200'), ew_icp.py (lot-line ICP refine),
  ew_assign.py (sample each parcel against the legend colors; district only at 80%+), qa.py (lot-line agreement).
- Fort Lee (raster): fl_seg.py (red-boundary segmentation) — in progress.

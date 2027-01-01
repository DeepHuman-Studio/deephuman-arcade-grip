# Regenerate and render

Python 3 with NumPy 2.0.2 for geometry/validation and Pillow for annotated views; a C++17 compiler for the optional CPU mesh renderer.

From the package root:
```sh
python3 -m pip install numpy==2.0.2 Pillow
python3 source/build_v2.py
python3 source/check_assembly.py
(cd stl && shasum -a 256 -c SHA256SUMS.txt)
```

The generated binary STLs share the complete assembly's coordinate frame. Mesh geometry may differ in bytes on another NumPy/runtime platform, so preserve the released copies where needed. mesh_validation.json contains filenames, actual bounds, assembly pose (common coordinates), part colours and exploded translations.

To reproduce the core visuals, using a POSIX shell and a C++17 compiler (from this directory's parent):
```sh
c++ -O3 -std=c++17 source/render_stl.cpp -o render_stl
./render_stl views/assembled.manifest.txt views/assembled_low.ppm views/assembled_low.tsv 2100 1350 -.50 -1.35 .58
./render_stl views/exploded.manifest.txt views/exploded.ppm views/exploded.tsv 2300 2050 -.72 -1.35 .94
python3 source/annotate_views.py
```

The renderer reads binary STL geometry and shows illustrative part colours. The annotation script uses Arial if present or a system font fallback. No external service or proprietary game code is included.

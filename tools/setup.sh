#!/bin/sh
# Restore the build workspace a fresh session needs (scripts use absolute /home/claude paths)
set -e
R=/home/claude/college_campus_maps/tools
mkdir -p /home/claude/scripts /home/claude/site_uky /home/claude/skill/hawk-eye-design-system/assets/logos
cp $R/scripts/* /home/claude/scripts/
cp $R/base/index.src.html /home/claude/site_uky/index.src.html
cp $R/logo/HEI_Primary_Orange-White.svg /home/claude/skill/hawk-eye-design-system/assets/logos/
pip list 2>/dev/null | grep -qi playwright && echo "playwright ok" || echo "WARNING: playwright missing"
python3 -c "import cv2, PIL; print('cv2/PIL ok')"
echo "workspace ready"

import re, glob, os
# disable gdm docs build (itstool not in chroot; docs not needed for the .gpkg)
for p in glob.glob("meson.build"):
    s = open(p).read()
    s2 = re.sub(r"^\s*subdir\(\x27docs\x27\)\s*$", "# docs disabled (no itstool)", s, flags=re.M)
    if s2 != s:
        open(p, "w").write(s2)
        print("disabled docs in", p)

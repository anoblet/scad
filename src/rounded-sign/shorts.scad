include <../common/common.scad>
use <rounded-sign.scad>
use <fonts/GoogleSans.ttf>

part = "all"; // "all", "base", or "text" for separate material exports.
baseThickness = 2;

module main() {
    // Keep the lettering face down on the build plate.
    translate([0, 0, baseThickness])
    rotate([180, 0, 0])
    rounded_sign(label = "Shorts", base_thickness = baseThickness, part = part);
}

main();
